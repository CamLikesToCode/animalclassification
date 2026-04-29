import streamlit as st
import pandas as pd
import webscraping
import test
import main
import requests
import os



st.title("Image Classification")
st.write("Distiguish any image between two categories")

category1 = st.text_input("Category 1: ")
category2 = st.text_input("Category 2: ")
image = st.file_uploader("Upload an image")

if image is not None:

    with open("testingimage.jpg", "wb") as f:
        f.write(image.getbuffer())

    st.success(f"Saved to 'testingimage.jpg' ")


submit_button = st.button("Submit details")


if submit_button and category1 and category2:
    status = st.empty()
    
    status.write("Image accepted!")
    

    #st.write(f"Searching for images")
    url = f"http://127.0.0.1:5000/findImages/{category1}/{category2}/"
    response = requests.get(url)
    status.write(response.text)

    #st.write(f"Training model")
    url = f"http://127.0.0.1:5000/trainingModel"
    response = requests.get(url)
    status.write(response.text)


    #st.write(f"Analyzing images")
    url = f"http://127.0.0.1:5000/analyzeImages/{category1}/{category2}"
    response = requests.get(url)
    status.write(response.text)


elif (category1 == "" or category2 == "") and submit_button:
    st.write("Please write a category.")
   