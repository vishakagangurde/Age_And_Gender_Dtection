

# import streamlit as st
# from PIL import Image
# import base64
# import numpy as np
# import tensorflow as tf
# import time

# # ================== PAGE CONFIGURATION ==================
# st.set_page_config(
#     page_title="Age & Gender Predictor",
#     page_icon="📷",
#     layout="centered"
# )

# # ================== BACKGROUND IMAGE FUNCTION ==================
# def set_bg_from_local(file_path):
#     try:
#         with open(file_path, "rb") as f:
#             data = f.read()
#         bin_str = base64.b64encode(data).decode()
#         page_bg_img = f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/jpg;base64,{bin_str}");
#             background-size: cover;
#         }}
#         </style>
#         """
#         st.markdown(page_bg_img, unsafe_allow_html=True)
#     except FileNotFoundError:
#         st.warning("`background.jpg` not found. Using plain background.")

# set_bg_from_local('background.jpg')

# # ================== SESSION STATE ==================
# if 'page' not in st.session_state:
#     st.session_state.page = 'welcome'

# # ================== LOAD MODEL ==================
# @st.cache_resource
# def load_model():
#     return tf.keras.models.load_model('age_gender_model.keras')

# model = load_model()
# gender_dict = {0: 'Male 👦', 1: 'Female 👧'}

# # ================== IMAGE PREPROCESSING ==================
# def preprocess_image(image, size=(128, 128)):
#     img = image.resize(size).convert('L')  # grayscale
#     img_array = np.array(img).reshape(1, size[0], size[1], 1) / 255.0
#     return img_array

# # ================== PREDICTION FUNCTION ==================
# def predict(model, image):
#     processed = preprocess_image(image)
#     pred = model.predict(processed)
#     gender_prob = pred[0][0][0]  # probability for female
#     gender = gender_dict[round(gender_prob)]
#     age = round(pred[1][0][0])
#     confidence = gender_prob if gender == "Female 👧" else 1 - gender_prob
#     return gender, age, confidence * 100

# # ================== PAGE 1: WELCOME ==================
# def welcome_page():
#     st.markdown(
#         "<div style='text-align: center; color: white; background-color: rgba(0,0,0,0.6); padding: 25px; border-radius: 10px;'>"
#         "<h1>Welcome to the Age & Gender Predictor</h1>"
#         "<p>An AI-powered tool to estimate age and gender from facial images.</p>"
#         "</div>",
#         unsafe_allow_html=True
#     )
#     st.write("")
#     if st.button("🚀 Try It Out!", use_container_width=True):
#         st.session_state.page = 'instructions'
#         st.rerun()

# # ================== PAGE 2: INSTRUCTIONS ==================
# def instructions_page():
#     st.markdown("<h1 style='color: white;'>📝 **Instructions & Tips**</h1>", unsafe_allow_html=True)
#     st.divider()

#     instructions_html = """
#     <style>
#         .instructions-container {
#             background-color: rgba(0, 0, 0, 0.6);
#             padding: 20px;
#             border-radius: 10px;
#         }
#         .instructions-container h3, .instructions-container li {
#             color: white !important;
#         }
#     </style>

#     <div class="instructions-container">
#         <h3>How to Get the Best Results:</h3>
#         <ul>
#             <li><b>Clear, Front-Facing Photos:</b> Use an image where the face is clearly visible, well-lit, and looking directly at the camera.</li>
#             <li><b>One Person Per Image:</b> The AI works best with a single face.</li>
#             <li><b>Minimal Obstructions:</b> Avoid images with hair, hands, or objects covering the face.</li>
#         </ul>
#         <h3>How to Use the App:</h3>
#         <ol>
#             <li><b>Choose Your Input Method:</b> Upload a photo or use your camera.</li>
#             <li><b>Upload or Capture:</b> Follow the prompts to select your image.</li>
#             <li><b>View the Results:</b> The AI will display the predicted age and gender.</li>
#         </ol>
#     </div>
#     """
#     st.markdown(instructions_html, unsafe_allow_html=True)
#     st.divider()

#     if st.button("✅ I Understand, Use It Now!", use_container_width=True):
#         st.session_state.page = 'predictor'
#         st.rerun()

# ================== PAGE 3: PREDICTOR ==================
# def predictor_page():
#     st.markdown("<h1 style='text-align: center; color: white;'>📷 **Age & Gender Prediction**</h1>", unsafe_allow_html=True)

#     st.markdown("""
#     <style>
#     [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
#         color: white !important;
#         font-size: 20px;
#     }
#     </style>
#     """, unsafe_allow_html=True)

#     st.divider()
# # ================== PAGE 3: PREDICTOR ==================
# # def predictor_page():
# #     st.markdown("<h1 style='text-align: center; color: white;'>📷 **Age & Gender Prediction**</h1>", unsafe_allow_html=True)

# #     st.markdown("""
# #     <style>
# #     [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
# #         color: white !important;
# #         font-size: 20px;
# #     }
# #     </style>
# #     """, unsafe_allow_html=True)

# #     st.divider()

#     def handle_prediction(image):
#         st.image(image, caption="Input Image", use_column_width=True)
#         with st.spinner("🔍 Predicting..."):
#             gender, age, conf = predict(model, image)

#         col1, col2, col3 = st.columns(3)
#         col1.metric("Predicted Gender", gender)
#         col2.metric("Predicted Age", f"{age} yrs")
#         col3.metric("Confidence", f"{conf:.1f}%")

#     uploaded_file = st.file_uploader("Upload a face image", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
#     if uploaded_file:
#         image = Image.open(uploaded_file)
#         handle_prediction(image)

#     st.divider()
#     if st.button("🏠 Start Over"):
#         st.session_state.page = 'welcome'
#         st.rerun()


#     def handle_prediction(image):
#         st.image(image, caption="Input Image", use_column_width=True)
#         with st.spinner("🔍 Predicting..."):
#             gender, age, conf = predict(model, image)

#         col1, col2, col3 = st.columns(3)
#         col1.metric("Predicted Gender", gender)
#         col2.metric("Predicted Age", f"{age} yrs")
#         col3.metric("Confidence", f"{conf:.1f}%")

#     input_method = st.radio(
#         "Choose your input method:",
#         ["🖼️ Upload Image", "📸 Use Webcam"],
#         horizontal=True,
#         label_visibility="collapsed"
#     )

#     if input_method == "🖼️ Upload Image":
#         uploaded_file = st.file_uploader("Upload a face image", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
#         if uploaded_file:
#             image = Image.open(uploaded_file)
#             handle_prediction(image)

#     # elif input_method == "📸 Use Webcam":
#     #     camera_input = st.camera_input("Webcam Feed", label_visibility="collapsed")
#     #     if camera_input:
#     #         image = Image.open(camera_input)
#     #         handle_prediction(image)

#     st.divider()
#     if st.button("🏠 Start Over"):
#         st.session_state.page = 'welcome'
#         st.rerun()

# # ================== ROUTING ==================
# if st.session_state.page == 'welcome':
#     welcome_page()
# elif st.session_state.page == 'instructions':
#     instructions_page()
# elif st.session_state.page == 'predictor':
#     predictor_page()


import streamlit as st
from PIL import Image
import base64
import numpy as np
import tensorflow as tf
import os

# ================== PAGE CONFIGURATION ==================
st.set_page_config(
    page_title="Age & Gender Predictor",
    layout="centered"
)

# ================== BACKGROUND IMAGE FUNCTION ==================
def set_bg_from_local(file_path):
    try:
        with open(file_path, "rb") as f:
            data = f.read()
        bin_str = base64.b64encode(data).decode()
        page_bg_img = f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{bin_str}");
            background-size: cover;
        }}
        </style>
        """
        st.markdown(page_bg_img, unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("`background.jpg` not found. Using plain background.")

set_bg_from_local('background.jpg')

# ================== SESSION STATE ==================
if 'page' not in st.session_state:
    st.session_state.page = 'welcome'

# ================== LOAD MODEL ==================
@st.cache_resource
def load_model():
    model_path = 'age_gender_model.keras'
    if not os.path.exists(model_path):
        st.error(f"Model file '{model_path}' not found. Please ensure it exists in the working directory.")
        return None
    try:
        return tf.keras.models.load_model(model_path)
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()
gender_dict = {0: 'Male ', 1: 'Female '}

# ================== IMAGE PREPROCESSING ==================
def preprocess_image(image, size=(128, 128)):
    img = image.resize(size).convert('L')  # grayscale
    img_array = np.array(img).reshape(1, size[0], size[1], 1) / 255.0
    return img_array

# ================== PREDICTION FUNCTION ==================
def predict(model, image):
    if model is None:
        return "N/A", "N/A", 0.0
    processed = preprocess_image(image)
    pred = model.predict(processed, verbose=0)
    # assuming model outputs: [gender_output, age_output]
    # and gender_output is a probability for female
    gender_prob = pred[0][0][0]
    gender = gender_dict[round(gender_prob)]
    age = round(pred[1][0][0])
    confidence = gender_prob if gender == "Female " else 1 - gender_prob
    return gender, age, confidence * 100

# ================== PAGE 1: WELCOME ==================
def welcome_page():
    st.markdown(
        "<div style='text-align: center; color: white; background-color: rgba(0,0,0,0.6); padding: 25px; border-radius: 10px;'>"
        "<h1>Welcome to the Age & Gender Predictor</h1>"
        "<p>An AI-powered tool to estimate age and gender from facial images.</p>"
        "</div>",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button(" Try It Out!", use_container_width=True):
        st.session_state.page = 'instructions'
        st.rerun()

# ================== PAGE 2: INSTRUCTIONS ==================
def instructions_page():
    st.markdown("<h1 style='color: white;'> **Instructions & Tips**</h1>", unsafe_allow_html=True)
    st.divider()

    instructions_html = """
    <style>
        .instructions-container {
            background-color: rgba(0, 0, 0, 0.6);
            padding: 20px;
            border-radius: 10px;
        }
        .instructions-container h3, .instructions-container li {
            color: white !important;
        }
    </style>

    <div class="instructions-container">
        <h3>How to Get the Best Results:</h3>
        <ul>
            <li><b>Clear, Front-Facing Photos:</b> Use an image where the face is clearly visible, well-lit, and looking directly at the camera.</li>
            <li><b>One Person Per Image:</b> The AI works best with a single face.</li>
            <li><b>Minimal Obstructions:</b> Avoid images with hair, hands, or objects covering the face.</li>
        </ul>
        <h3>How to Use the App:</h3>
        <ol>
            <li><b>Upload a Photo:</b> Choose an image file (jpg, jpeg, png).</li>
            <li><b>View the Results:</b> The AI will display the predicted age and gender.</li>
        </ol>
    </div>
    """
    st.markdown(instructions_html, unsafe_allow_html=True)
    st.divider()

    if st.button(" I Understand, Use It Now!", use_container_width=True):
        st.session_state.page = 'predictor'
        st.rerun()

# ================== PAGE 3: PREDICTOR ==================
def predictor_page():
    st.markdown("<h1 style='text-align: center; color: white;'>📷 **Age & Gender Prediction**</h1>", unsafe_allow_html=True)

    st.markdown("""
    <style>
    [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.divider()

    def handle_prediction(image):
        st.image(image, caption="Input Image", use_column_width=True)
        with st.spinner("🔍 Predicting..."):
            gender, age, conf = predict(model, image)

        col1, col2, col3 = st.columns(3)
        col1.metric("Predicted Gender", gender)
        col2.metric("Predicted Age", f"{age} yrs" if isinstance(age, (int, float)) else age)
        col3.metric("Confidence", f"{conf:.1f}%" if isinstance(conf, (int, float)) else "N/A")

    uploaded_file = st.file_uploader("Upload a face image", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
    if uploaded_file:
        try:
            image = Image.open(uploaded_file)
            handle_prediction(image)
        except Exception as e:
            st.error(f"Failed to process image: {e}")

    st.divider()
    if st.button(" Start Over"):
        st.session_state.page = 'welcome'
        st.rerun()

# ================== ROUTING ==================
if st.session_state.page == 'welcome':
    welcome_page()
elif st.session_state.page == 'instructions':
    instructions_page()
elif st.session_state.page == 'predictor':
    predictor_page()
