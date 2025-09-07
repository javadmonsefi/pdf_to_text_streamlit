import streamlit as st
import fitz  # PyMuPDF
import io

st.title("PDF to Text Extractor ...")

upload_file = st.file_uploader("Upload your PDF", type="pdf")
bt = st.button("Extract Text")

if upload_file and bt:
    my_pdf = fitz.open(stream=upload_file.read(), filetype="pdf")
    full_text = ""

    for i in range(len(my_pdf)):
        page = my_pdf[i]
        text = page.get_text("text")
        st.markdown(text)
        st.divider()
        full_text += text + "\n"  # جمع‌آوری متن برای ذخیره

    # دکمه ذخیره فایل
    if full_text:
        text_bytes = io.BytesIO(full_text.encode("utf-8"))
        st.download_button(
            label="📥 Download Extracted Text",
            data=text_bytes,
            file_name="extracted_text.txt",
            mime="text/plain"
        )


# To run this app:
# Open the command prompt (Ctrl + ~) and run: streamlit run main.py
# To stop the app, press Ctrl + z in the command prompt.
