import cv2
import os
import time
from google import genai
from google.genai import types


API_KEY = 'YOUR_GEMINI_API_KEY_HERE' 

# Initialize the Gemini Client
client = genai.Client(api_key=API_KEY)

# Open webcam (Change 0 to 1 if you want to switch to an external USB camera)
cap = cv2.VideoCapture(0)

print("🚀 Dynamic Mirror-Flipped AR Overlay Live!")
print("1. Hold an object and press SPACEBAR to scan.")
print("2. Press 'c' to clear the on-screen text.")
print("3. Press 'q' to quit.")

# Variable to hold the text we want to show on screen
overlay_lines = []

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read from webcam.")
        break

    # 🔄 FLIP THE FRAME HORIZONTALLY (Acts like a natural mirror)
    frame = cv2.flip(frame, 1)

    # --- DRAW THE AR OVERLAY BOX IF TEXT EXISTS ---
    if overlay_lines:
        # Create a semi-transparent dark background block for text readability
        overlay = frame.copy()
        cv2.rectangle(overlay, (20, 20), (480, 160), (0, 0, 0), -1)
        # Apply the overlay overlay with 65% opacity
        cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)

        # Draw each line of text onto the frame
        y_offset = 55
        for line in overlay_lines:
            cv2.putText(
                frame, 
                line, 
                (35, y_offset), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.55,                # Font scale (size)
                (255, 255, 255),     # Color (White text)
                1,                   # Thickness
                cv2.LINE_AA
            )
            y_offset += 35 # Spacing for the next line

    # Show the mirrored video window
    cv2.imshow("apiprojects - Live Feed", frame)

    key = cv2.waitKey(1) & 0xFF

    # IF SPACEBAR IS PRESSED:
    if key == ord(' '):
        print("\n📸 Scanning object...")
        overlay_lines = ["Scanning... please wait."]
        
        # We temporarily save the frame *after* it's flipped so the AI sees what you see
        temp_image_path = "snapshot.jpg"
        cv2.imwrite(temp_image_path, frame)

        try:
            with open(temp_image_path, 'rb') as f:
                image_bytes = f.read()

            # Call Gemini Flash to extract the text description
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=[
                    types.Part.from_bytes(data=image_bytes, mime_type='image/jpeg'),
                    "Identify the object. Provide exactly 3 lines of output. Line 1: 'Object: [Name]'. Line 2: 'Material: [Material]'. Line 3: 'Use: [One short use case]'."
                ]
            )
            
            # Parse response into a clean list of lines
            ai_text = response.text.strip()
            overlay_lines = [line.strip() for line in ai_text.split('\n') if line.strip()][:3]

        except Exception as e:
            overlay_lines = ["API Error. Check terminal."]
            print(f"❌ Error: {e}")
        
        # Clean up the file image resource
        if os.path.exists(temp_image_path):
            os.remove(temp_image_path)

    # IF 'C' IS PRESSED: Clear the text overlay
    elif key == ord('c'):
        overlay_lines = []
        print("Screen cleared.")

    # IF 'Q' IS PRESSED: Quit
    elif key == ord('q'):
        break

# Clean up window frames and camera tracking loops
cap.release()
cv2.destroyAllWindows()