# Emotion Detection App

A simple web application built with Streamlit that allows users to detect emotions from images and videos. This project leverages the `deepface` library for its powerful facial analysis capabilities.

<!-- It's a good idea to add a screenshot of your app here! -->
<!-- !Screenshot of the app -->

## 🚀 Features

-   **Image Emotion Detection**: Upload an image (JPG, JPEG, PNG) to see the dominant emotion detected in a face.
-   **Video Emotion Detection**: Upload a video (MP4, AVI, MOV) to see emotion detection on a frame-by-frame basis.
-   **Configurable Frame Processing**: Use a slider to adjust how frequently frames are analyzed in a video.
-   **Simple UI**: Easy-to-use interface for uploading media and viewing results.

## 🛠️ Technologies Used

-   **Backend**: Python
-   **Web Framework**: Streamlit
-   **Facial Analysis**: DeepFace
-   **Image/Video Processing**: OpenCV-Python, Pillow (PIL)
-   **Numerical Operations**: NumPy

## ⚙️ Setup and Installation

Follow these steps to get the project running on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### 2. Create a Virtual Environment (Recommended)

It's good practice to create a virtual environment to manage project dependencies.

```bash
# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

Install the required Python packages using the provided `requirements.txt` file.

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Once the setup is complete, you can run the Streamlit application with the following command:

```bash
streamlit run app.py
```

This will start the application and open it in a new tab in your default web browser.

## 📖 Usage

1.  **Launch the application** using the command above.
2.  **Select an option**: Choose either 'Image' or 'Video' from the dropdown menu.
3.  **Upload a file**: Click the "Browse files" button to upload your media.
4.  **Adjust Settings (for Video)**: If you selected 'Video', you can use the slider to change how many frames are skipped between analyses.
5.  **View the results**:
    -   For an **image**, the uploaded image will be displayed, followed by the detected dominant emotion.
    -   For a **video**, the application will process the video, displaying analyzed frames with the detected emotion written on them.