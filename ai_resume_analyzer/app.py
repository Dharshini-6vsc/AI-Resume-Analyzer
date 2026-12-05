import streamlit as st
import pandas as pd
import plotly.express as px
from resume_parser import extract_resume_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import rank_roles, analyze_role
from roadmap_generator import generate_roadmap

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.caption("An educational tool for resume-to-role comparison. Scores are estimates, not hiring decisions.")

with st.sidebar:
    st.header("About this project")
    st.write("Upload a PDF or DOCX resume to discover relevant skills, role matches and learning suggestions.")
    st.info("Your uploaded resume is processed in memory and is not saved by this application.")

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx"])
if uploaded:
    try:
        raw_text = extract_resume_text(uploaded)
        cleaned = clean_text(raw_text)
        if len(cleaned.strip()) < 40:
            st.error("Not enough text was extracted. If this is a scanned PDF, run OCR on it first and upload a text-based PDF.")
            st.stop()
        skills = extract_skills(cleaned)
        roles = rank_roles(cleaned)
        st.success(f"Successfully processed: {uploaded.name}")
        c1, c2, c3 = st.columns(3)
        c1.metric("Skills detected", len(skills))
        c2.metric("Roles compared", len(roles))
        c3.metric("Top role match", f"{roles.iloc[0]['match_score']}%" if not roles.empty else "—")

        left, right = st.columns([1, 1])
        with left:
            st.subheader("Extracted skills")
            if skills:
                st.write(" · ".join(skills))
            else:
                st.warning("No dictionary skills detected. Add relevant skills to your resume or extend data/skill_dictionary.csv.")
        with right:
            st.subheader("Top three recommended roles")
            st.dataframe(roles.head(3), use_container_width=True, hide_index=True)

        st.subheader("Role match overview")
        chart = px.bar(roles, x="job_role", y="match_score", range_y=[0, 100], labels={"job_role":"Job role", "match_score":"Match score (%)"})
        st.plotly_chart(chart, use_container_width=True)

        st.subheader("Target-role skill-gap analysis")
        selected_role = st.selectbox("Choose a target role", roles["job_role"].tolist())
        result = analyze_role(cleaned, selected_role)
        a, b = st.columns(2)
        with a:
            st.markdown("**Skills found**")
            st.write(", ".join(result["found"]) if result["found"] else "No listed skills found.")
        with b:
            st.markdown("**Skills not detected**")
            st.write(", ".join(result["missing"]) if result["missing"] else "All listed role skills were detected.")
        st.caption("A missing keyword does not prove that you lack the skill; it may simply be described differently in your resume.")

        st.subheader("Suggested learning roadmap")
        roadmap = generate_roadmap(result["missing"])
        st.table(pd.DataFrame(roadmap, columns=["Week", "Learning focus", "Suggested activity"]))

        report = ["AI RESUME ANALYSIS REPORT", f"File: {uploaded.name}", f"Detected skills: {', '.join(skills)}", "", "ROLE MATCHES"]
        report += [f"{r.job_role}: {r.match_score}%" for r in roles.itertuples()]
        report += ["", f"TARGET ROLE: {selected_role}", f"Skills found: {', '.join(result['found'])}", f"Skills not detected: {', '.join(result['missing'])}", "", "LEARNING ROADMAP"]
        report += [f"Week {w}: {topic} — {activity}" for w, topic, activity in roadmap]
        report += ["", "Note: Scores are educational estimates, not recruiter decisions."]
        st.download_button("Download analysis report (.txt)", "\n".join(report), file_name="resume_analysis_report.txt", mime="text/plain")
    except Exception as exc:
        st.error(f"Could not process this file: {exc}")
else:
    st.info("Choose a PDF or DOCX resume above to begin.")
    st.markdown("**Workflow:** Upload → Extract → Clean → Detect skills → Compare roles → Identify gaps → Learning roadmap")
