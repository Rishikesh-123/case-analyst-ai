import streamlit as st
from anthropic import Anthropic
from dotenv import load_dotenv
import PyPDF2
import os


#Load API key from .env file
load_dotenv()

#Connect to Claude
client= Anthropic()

def extract_text_from_pdf(pdf_file):
    pdf_reader=PyPDF2.PdfReader(pdf_file)
    text=""
    for page in pdf_reader.pages:
        text+=page.extract_text()
    return text

def analyze_case_study(text):
    message=client.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=16000,
        messages=[
            {
                "role":"user",
                "content": f"""You are an expert MBA case study analyst.
                Analyze the following case study and provide a structured analysis with these sections:
                1. **Core Problem** - What is the central challenge or decision?
                2. **Key Stakeholders** - Who are the main parties involved?
                3. **Financial Highlights** - Key numbers, metrics, or financial data
                4. **Strategic Options** - What are the possible courses of action?
                5. **Recommendation** - What should the company do and why?
                Case Study:
                {text}"""
            }
        ]
    )
    if message.stop_reason=="refusal":
        return "Claude declined to analyze this document."
    #Newer models can send a thinking block first, so keep only the text blocks
    analysis="".join(block.text for block in message.content if block.type=="text")
    if message.stop_reason=="max_tokens":
        analysis+="\n\n*The analysis was cut off because it reached the length limit.*"
    return analysis

#UI starts here
st.title("Case Analyst AI")
st.subheader("Upload  your MBA case study and get instant structured analysis")

#File uploader
uploaded_file=st.file_uploader("Upload your case study PDF", type="pdf")

#Analyze button
if uploaded_file is not None:
    if st.button("Analyze Case Study"):
        with st.spinner("Analysing your case sutdy..."):
            #Extract text from PDF
            raw_text=extract_text_from_pdf(uploaded_file)
            #Send to Claude
            analysis=analyze_case_study(raw_text)
            #Display  results
            st.success("Analysis Complete!")
            st.markdown(analysis)

