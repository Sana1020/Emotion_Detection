import streamlit as st
import cv2
import deepface
from deepface import DeepFace
from PIL import Image
import numpy as np
import tempfile
import os

##GUI
st.title("Emotion Detection App")
st.write("Upload an image or video to detect emotions.")


def Analyze_Emotion(img_vid):
    try:
        analysis = DeepFace.analyze(img_vid, actions = ['emotion'],enforce_detection=False)
        return analysis[0]['emotion']
    except ValueError as e:
        st.error(f'Error analyzing file: {e}')
        return None



options = st.selectbox('Select an option',('Image', 'Video'))

if options == 'Image':
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        img_array = np.array(image)
        st.image(img_array, caption='Uploaded Image.')
        emtion_scores =Analyze_Emotion(img_array)  
        if emtion_scores:
            #emtion_scores = {'Happy': 0.5, 'Sad': 0.7, 'Angry': 0.1, 'Surprise': 0, 'Fear': 0, 'Disgust': 0}
            detected_emotion = max(emtion_scores, key=emtion_scores.get)
            st.write(f'Detected Emotion: {detected_emotion}')
        else:
            st.write("No emotion detected or an error occurred.")
            
if options == 'Video':
    video_file = st.file_uploader("Choose a video...", type=["mp4", "avi", "mov"])
    frame_processing_interval = st.slider("Process one frame every 'n' frames:", min_value=1, max_value=100, value=30, key="frame_interval")

    if video_file is not None:
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(video_file.read())
        video_path = tfile.name

        try:
            video = cv2.VideoCapture(video_path)
            frame_count = 0
            st_frame = st.empty()

            while video.isOpened():
                ret, frame = video.read()
                if not ret:
                    break
                
                frame_count += 1
                if frame_count % frame_processing_interval == 0:
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    emotion_scores = Analyze_Emotion(frame_rgb)
                    
                    detected_emotion = "No emotion detected"
                    if emotion_scores:
                        detected_emotion = max(emotion_scores, key=emotion_scores.get)
                    
                    cv2.putText(frame, detected_emotion, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                    st_frame.image(frame, channels="BGR", caption=f"Frame {frame_count}")
            video.release()
            cv2.destroyAllWindows()  # حل مشكلة الملف مفتوح
            st.write("Video processing completed.")
        finally:
            # محاولة حذف الملف مؤمنة من PermissionError
            try:
                os.remove(video_path)
            except PermissionError:
                st.warning("Could not delete temporary video file. It may still be in use.")
