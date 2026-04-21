import streamlit as st
from convert import process_universal_zip

st.set_page_config(page_title="Universal ZIP to PDF", page_icon="🧠")

st.title("📦 Universal ZIP to PDF Merger")
st.write("Upload a ZIP containing Images and PDFs to merge them into one file.")

uploaded_file = st.file_uploader("Choose a ZIP file", type="zip")

if uploaded_file is not None:
    if st.button("🚀 Convert & Merge"):
        with st.spinner("Processing your mixed-media ZIP..."):
            try:
                # Process the file
                pdf_bytes = process_universal_zip(uploaded_file)
                
                # Show success and download button
                st.success("Conversion Complete!")
                st.download_button(
                    label="📥 Download Merged PDF",
                    data=pdf_bytes,
                    file_name="merged_output.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Something went wrong: {e}")