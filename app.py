import streamlit as st
import os
import json
from llm import generate_ddr_json

st.set_page_config(page_title="UrbanRoof DDR Generator", layout="wide")

# ------------------ HEADER ------------------
col1, col2 = st.columns([1, 4])

with col1:
    st.image("assets/logo.png", width=120)

with col2:
    st.title("UrbanRoof AI DDR Generator")
    st.caption("Generate Detailed Diagnostic Reports using AI")

st.markdown("---")

# ------------------ FILE UPLOAD ------------------
st.subheader("📂 Upload Input Files")

col1, col2 = st.columns(2)

with col1:
    inspection_file = st.file_uploader("Upload Inspection File", type=["txt"])

with col2:
    thermal_file = st.file_uploader("Upload Thermal File", type=["txt"])

# ------------------ PREVIEW ------------------
if inspection_file:
    st.expander("Preview Inspection File").write(
        inspection_file.read().decode("utf-8")[:500]
    )

if thermal_file:
    st.expander("Preview Thermal File").write(
        thermal_file.read().decode("utf-8")[:500]
    )

# ------------------ GENERATE BUTTON ------------------
st.markdown("---")

if st.button("🚀 Generate DDR Report", use_container_width=True):

    if not inspection_file or not thermal_file:
        st.error("Please upload both files")
    else:
        ins_text = inspection_file.read().decode("utf-8")
        th_text = thermal_file.read().decode("utf-8")

        # Progress bar
        progress = st.progress(0)

        with st.spinner("🔍 Analyzing with AI..."):
            progress.progress(20)
            report_json = generate_ddr_json(ins_text, th_text)

        # Save JSON
        os.makedirs("data", exist_ok=True)
        with open("data/report.json", "w") as f:
            f.write(report_json)

        progress.progress(60)

        # Generate DOCX
        with st.spinner("📄 Generating Premium Report..."):
            os.system("node report_generator.js")

        progress.progress(100)

        st.success("✅ Report Generated Successfully!")

        # ------------------ DOWNLOAD ------------------
        file_path = "outputs/UrbanRoof_DDR_Flat103.docx"

        with open(file_path, "rb") as file:
            st.download_button(
                label="📥 Download Final DDR Report",
                data=file,
                file_name="UrbanRoof_DDR.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )