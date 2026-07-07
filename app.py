import os
import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="Scarlet Study Agent", page_icon="📚")
st.title("📚 Scarlet Study Agent")
st.write("Upload a syllabus or notes PDF to extract deadlines, make study plans, and create quizzes.")

if not API_KEY:
    st.warning("Add your Gemini API key to the .env file first.")
else:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-1.5-flash-8b")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

def extract_pdf_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def ask_agent(prompt):
    response = model.generate_content(prompt)
    return response.text

if uploaded_file and API_KEY:
    document_text = extract_pdf_text(uploaded_file)
    st.success("PDF uploaded successfully.")

    if st.button("Extract Deadlines"):
        prompt = f"""
        Extract all assignments, exams, quizzes, projects, due dates, and important course dates.
        Format the answer clearly.

        Document:
        {document_text}
        """
        st.markdown(ask_agent(prompt))

    if st.button("Create Study Plan"):
        prompt = f"""
        Create a weekly study plan based on this course document.
        Make it simple, realistic, and student-friendly.

        Document:
        {document_text}
        """
        st.markdown(ask_agent(prompt))

    if st.button("Generate Quiz"):
        prompt = f"""
        Create 10 practice quiz questions from this document.
        Include the answers at the end.

        Document:
        {document_text}
        """
        st.markdown(ask_agent(prompt))

    question = st.text_input("Ask the study agent a question")

    if question:
        prompt = f"""
        Answer the student's question using only the uploaded document.
        If the answer is not in the document, say that clearly.

        Document:
        {document_text}

        Question:
        {question}
        """
        st.markdown(ask_agent(prompt))
