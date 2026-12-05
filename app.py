import streamlit as st
import fitz
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

st.title("📚 PDF Question Bank - AI Answers")

pdf = st.file_uploader("Upload your PDF", type="pdf")

if pdf:
    doc = fitz.open(stream=pdf.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text() + "\n"

    q = st.text_input("Ask your question here")

    if q:
        prompt = f"Answer the question based only on the PDF content given below. Give clear, simple answer in English.\n\nPDF Content:\n{text[:15000]}\n\nQuestion: {q}"
        res = model.generate_content(prompt)
        st.write(res.text)