import streamlit as st
from pypdf import PdfReader
from groq import Groq

st.title("📄 Chat with Your PDF")

api_key = st.text_input("Apni Groq API Key yahan paste karein:").strip()
pdf_file = st.file_uploader("Apni PDF file upload karein", type="pdf")

if pdf_file and api_key:
    if not api_key.startswith("gsk_"):
        st.warning("⚠️ Bhai yeh Groq key nahi hai! Key 'gsk_' se shuru honi chahiye.")
    else:
        reader = PdfReader(pdf_file)
        pdf_text = ""
        for page in reader.pages:
            pdf_text += page.extract_text() or ""

        question = st.text_input("Is PDF ke baare mein kuch bhi poochein:")

        if question:
            with st.spinner("Jawab dhoondh raha hoon..."):
                try:
                    client = Groq(api_key=api_key)
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {"role": "system", "content": "Sirf diye gaye PDF text ke aadhar par Hindi ya English mein jawab do."},
                            {"role": "user", "content": f"PDF Text:\n{pdf_text[:15000]}\n\nSawal: {question}"}
                        ]
                    )
                    st.success("### Jawab:")
                    st.write(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Asli wajah: {e}")