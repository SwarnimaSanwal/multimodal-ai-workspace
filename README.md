<<<<<<< HEAD
# OmniSight-AI: Multimodal Real-Time Vision & Conversational Engine

OmniSight-AI is an end-to-end multimodal AI workspace demonstrating the integration of real-time computer vision pipelines and stateful large language model interfaces. The repository contains two decoupled subsystems: an Augmented Reality (AR) HUD webcam feed that extracts physical object data instantly, and an interactive web chatbot equipped with session-based conversational memory.

Both engines leverage the highly optimized **Gemini 2.5 Flash** model for sub-second, low-latency execution directly via a Python client environment.

---

## 🛠️ Tech Stack & Key Architectures

* **Core Runtime:** Python 3.11+
* **Machine Learning Interface:** Google GenAI SDK (Gemini 2.5 Flash API)
* **Computer Vision Processing:** OpenCV (`opencv-python`)
* **Web UI Framework:** Streamlit (For stateful session rendering)
* **Environment Isolation:** Python Virtual Environments (`venv`)

---

## 🏗️ System Architecture & Data Flow



### 1. Real-Time AR Overlay Engine (`app.py`)
* Captures raw binary frames via a live video stream thread using OpenCV.
* Electronically flips the incoming frame over its horizontal axis ($Y\text{-axis}$) to align with user perspective (Mirror-Flipped View).
* On user trigger, freezes the frame, serializes the local array to an optimized `.jpg` layer, and chunks the bytes across Google’s vision endpoint.
* Returns a structured payload parsed into a dynamic UI bounding block overlay directly mapped onto the video buffer with standard typographic configurations using `cv2.putText`.

### 2. Conversational State Machine (`chat_app.py`)
* Implements a decoupled client-server web interface via Streamlit.
* Solves the typical stateless execution limits of web scripts by initializing a context tracker using `st.session_state.chat_history`.
* Appends historical structured interaction nodes dynamically, maintaining sequence arrays to supply full context blocks during inference.

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed on your system. Obtain a free developer key from the [Google AI Studio Console](https://aistudio.google.com/).

### 2. Installation & Environment Setup
Clone the repository and spin up your isolated development environment:

```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/apiprojects.git](https://github.com/YOUR_USERNAME/apiprojects.git)
cd apiprojects

# Initialize and activate the virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install the dependencies
pip install opencv-python google-genai streamlit
=======
# multimodal-ai-workspace
A real-time AI engine combining computer vision and text interfaces. Features an AR object analysis camera feed and an intelligent conversational chatbot powered by Gemini 2.5 Flash
>>>>>>> 9d77d30e5daeb5fdd2baaef9b83fdc3c0e478f05
