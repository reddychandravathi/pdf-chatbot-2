import streamlit as st
import re
from PyPDF2 import PdfReader

st.title("Chat with your PDF")

pdf = st.file_uploader("Upload PDF", type="pdf")

if pdf:
    reader = PdfReader(pdf)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    st.success("PDF uploaded! Now ask questions.")
    q = st.text_input("Ask a question:")

    if q:
        q_clean = re.sub(r'[^a-z0-9 ]', '', q.lower())
        words = [w for w in q_clean.split() if w not in ['what','is','define','explain','the','a','an','how','tell','me','about']]
        lines = text.split('\n')
        best = ""
        best_score = 0
        for line in lines:
            score = sum(1 for w in words if w in line.lower())
            if score > best_score:
                best_score = score
                best = line
        if best_score > 0:
            st.write("Answer:", best)
        else:
            st.write("Sorry, answer not found. Try asking differently.")