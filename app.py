import streamlit as st
import PyPDF2
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get instant analysis")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    st.success("Resume Uploaded Successfully")

    st.subheader("Resume Content")

    st.write(text)
    skills = [
    "Python", "C", "C++", "Java", "SQL",
    "Machine Learning", "Artificial Intelligence",
    "Data Science", "IoT", "HTML", "CSS",
    "JavaScript", "Networking"
]

found_skills = []

for skill in skills:
    if skill.lower() in text.lower():
        found_skills.append(skill)

st.subheader("Detected Skills")

if found_skills:
    for skill in found_skills:
        st.write("✅", skill)
else:
    st.write("No skills detected")
    st.subheader("Resume Score")

score = 0

if len(found_skills) >= 5:
    score += 50
elif len(found_skills) >= 3:
    score += 30
else:
    score += 10

if "project" in text.lower():
    score += 20

if "internship" in text.lower():
    score += 20

if "certificate" in text.lower() or "certification" in text.lower():
    score += 10

st.progress(score)

st.write(f"Your Resume Score: {score}/100")
st.subheader("Suggestions to Improve Resume")

if score < 50:
    st.warning("⚠️ Your resume needs significant improvement.")

if len(found_skills) < 5:
    st.info("📌 Add more technical skills to your resume.")

if "project" not in text.lower():
    st.info("📌 Add project details to showcase your practical experience.")

if "internship" not in text.lower():
    st.info("📌 Add internship experience if available.")

if "certificate" not in text.lower() and "certification" not in text.lower():
    st.info("📌 Add certifications to strengthen your profile.")

if score >= 80:
    st.success("🎉 Excellent Resume! Keep it up.")
    st.subheader("ATS Score")

ats_score = min(score + 10, 100)

report = f"""
AI Resume Analyzer Report

Detected Skills:
{', '.join(found_skills)}

Resume Score: {score}/100

ATS Score: {ats_score}/100
"""

st.download_button(
    label="📥 Download Report",
    data=report,
    file_name="resume_report.txt",
    mime="text/plain"
)