import streamlit as st
from analyser import analyze_resume
from pdf_reader import extract_text

# Page Configuration
st.set_page_config(
    page_title="KarthiK's Resume Analyzer",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("KarthiK's Resume Analyzer")
st.write("Upload your resume in PDF format, and I will analyze it for you.")

# Upload PDF
uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

if uploaded_file:
    # Extract Text
    with st.spinner("Reading resume..."):
        resume = extract_text(uploaded_file)

    st.success("Resume read successfully!")

    # Analyze Resume
    if st.button("Analyze Resume"):
        with st.spinner("Analyzing resume..."):
            result = analyze_resume(resume)

        st.success("Resume analysis completed!")

        # Display Result
        st.markdown("## Analysis Result")
        st.write(result)

        # Download Result
        st.download_button(
            label="📥 Download Analysis",
            data=result,
            file_name="analysis_result.txt",
            mime="text/plain"
        )