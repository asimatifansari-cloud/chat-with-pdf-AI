import streamlit as st
from pypdf import PdfReader
from groq import Groq

st.title("📄 Chat with Your PDF")

api_key = st.secrets["GROQ_API_KEY"]
pdf_file = st.file_uploader("Upload your PDF document", type="pdf")

if pdf_file:
    reader = PdfReader(pdf_file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    question = st.text_input("Ask a question about this PDF:")

    if question:
        with st.spinner("Searching for the answer..."):
            try:
                client = Groq(api_key=api_key)
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "system", "content": "Answer clearly in English based only on the provided PDF text."},
                        {"role": "user", "content": f"PDF Text:\n{pdf_text[:15000]}\n\nQuestion: {question}"}
                    ]
                )
                st.success("### Answer:")
                st.write(response.choices[0].message.content)
            except Exception as e:
                st.error(f"An error occurred: {e}")
