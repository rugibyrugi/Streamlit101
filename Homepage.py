import streamlit as st
import pandas as pd
from streamlit import metric
import time

@st.dialog("Login Dialog")
def login():
    username = st.text_input("Enter your username: ", value='')
    password = st.text_input("Enter your password: ", value='')

    if st.button("Login Btn"):
        st.success(f"Logged in successfully{username}")
st.title("This is a sample title")
st.header("This is a header")
st.subheader("This is a subheader")
st.write("Hello World")
st.caption("This is a caption")


st.code("my_number = 21")
st.code("""
st.title("This is a sample title")
st.header("This is a header")
st.subheader("This is a subheader")
st.write("Hello World")
st.caption("This is a caption")
""")


with st.echo():
    st.write("This is a st.echo() implementation")

st.divider()
st.write("Something")
st.write("-----------------")

#df = pd.read_csv("world-athletics_all-time-top-lists.csv")
#st.dataframe(df.head())

#st.subheader("Editable dataframe")
#edited_df = st.data_editor(df)
#st.dataframe(edited_df.head())

metric("Temperature", "28°C", "3 °C")
metric("Humidity", "65%", "-5%")

st.button("Click me")
submit_button = st.button("Submit")
if submit_button:
    st.write("Submitted")

st.write("What was your experience like at eMobilis Technology Institute?")
emobilis_feedback = st.feedback()
st.write(emobilis_feedback)
if emobilis_feedback==1:
    st.write("You have successfully submitted an eMobilis feedback")
elif emobilis_feedback==0:
    st.write("Thank you for submitting an eMobilis feedback. We hope to improve next time")

st.write("Please rate our services from 1 to 5 stars:")
stars_ratings = st.feedback("stars")
if stars_ratings:
    if stars_ratings==0:
        st.write(f"We will try to improve our services")
    elif stars_ratings==1:
        st.write("Thank you for your feedback. We hope to improve next time")
    elif stars_ratings==2:
        st.write("Glad you had a good experience. We will strive to do better")
    elif stars_ratings==3:
        st.write("Wow! We are thrilled you had a good experience.")
    elif stars_ratings==4:
        st.write("Awesome! We are thrilled you had a good experience.")

terms_checkbox = st.checkbox("I agree to the terms and conditions")

st.toggle("Enable notifications")

gender = st.radio("Gender:", ("Male", "Female"))

country = st.selectbox("Select your country", ["Kenya", "Uganda", "Tanzania"])

p_languages = st.multiselect("Select your preferred programming language:", ["Python", "Java", "C++"])
st.write(p_languages)

cloth_size = st.select_slider("Select the size of your tshirt:", ["XS", "S", "M", "L", "XL", "XXL", "XXXL"])
st.write(cloth_size)

#Number inputs
user_age = st.number_input("Enter your age: ", min_value=0, max_value=110, value=25)

years_of_experience = st.slider("Enter your experience level in years: ", min_value=0, max_value=15, value=1)

appointment_date = st.date_input("Select your appointment date: ", value='2020-07-31')
appointment_time = st.time_input("Select your appointment time: ", value='09:00')

#text inputs
full_name = st.text_input("Enter your full name: ", value='')
st.write(f"Hello {full_name}!")

st.text_area("Describe your experience at eMobilis Technology Institute: ", height=150)

#uploading files
uploaded_photo = st.file_uploader("Upload your profile photo: ", type=['jpg', 'png', 'jpeg', 'avif', 'webp'])
st.write(uploaded_photo)

profile_photo = st.camera_input("Take a photo that will be used as your profile photo")
if profile_photo:
    st.image(profile_photo)

st.color_picker("Pick your favourite colour: ", '#ffffff')

col1, col2, col3 = st.columns(3)
with col1:
    st.write("This is column 1")
with col2:
    st.write("This is column 2")
with col3:
    st.write("This is column 3")

login()

with st.expander("Click to view more details on the contract"):
    favourite_color = st.selectbox("Select your favourite color: ", ["Black", "White", "Red", "Green"])
    st.write("You have selected your favourite color: ", favourite_color)

with st.spinner("Loading data..."):
    time.sleep(5)
    st.write("Loading data completed")

st.balloons()
st.snow()

st.success("Data loaded successfully")
st.info("This is the main page")
st.warning("This is the warning page")
try:
    st.writ("This is a write message")
except Exception as e:
    st.error(f"An error occured: {e}")
st.error("This is the error page")

st.toast("This is the toast message", duration=5, icon="😄")
st.write("I am so happy today :smiley:")
