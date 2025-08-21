from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.vectorstores import Chroma 
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
from PIL import Image

# Load environment variables
load_dotenv()

# call streamlit app
st.title("LangChain - Google Vertex AI Demo")
st.header("Enter your message & select an image below:") 

input = st.text_input("Enter your message:")

uploaded_file = st.file_uploader("Choose an Image", type=["jpg", "jpeg", "png"])
image = ""

# load the model & function

def get_response(input, image):
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        max_tokens=None,
    )
    message = [
        (
            "system", """You are a helpful assistant that answers questions based on 
            the provided image and input text. If the answer is not there, just say i dont't know
            
            {image}
            """
        ), 
        (
            "human", "{input}"
        )
    ]
    
    prompt = ChatPromptTemplate.from_messages(message)
    output_parser = StrOutputParser()
    
    chain = prompt | llm | output_parser
    
    response = chain.invoke(
        {
            "image": image,
            "input": input
        }
    )
    
    return response
 
    
    
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    
    # Display the image
    st.image(image)

submit_btn = st.button("Get Response")

if submit_btn:
    # Ensure `input` and `get_response` are defined
    response = get_response(input, image)
    st.write(response)