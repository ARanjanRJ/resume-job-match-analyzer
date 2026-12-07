import streamlit as st
from core import compare_resume_to_job

st.set_page_config(page_title="Resume-to-Job Match Checker", page_icon="🎯", layout="wide")
st.title("🎯 Resume-to-Job Match Checker")
st.caption("Compare your resume with a job post and see which skills line up.")
st.info("Add your resume and the job post you are interested in. The comparison will show which listed skills appear in both.")

left, right = st.columns(2)
with left:
    resume_file = st.file_uploader("Resume file (TXT)", type=["txt"])
    resume_text = resume_file.read().decode("utf-8", errors="ignore") if resume_file else st.text_area("Or paste resume text", height=260)
with right:
    job_text = st.text_area("Paste job description", height=330, placeholder="Paste the complete job description here...")

if st.button("Compare my resume", type="primary", use_container_width=True):
    if not resume_text.strip() or not job_text.strip():
        st.error("Please provide both resume content and a job description.")
    else:
        result = compare_resume_to_job(resume_text, job_text)
        matched, missing, score = result["matched"], result["missing"], result["score"]
        a, b, c = st.columns(3)
        a.metric("Keyword overlap", f"{score}%")
        b.metric("Matched skills", len(matched))
        c.metric("Skills not found", len(missing))
        st.progress(score / 100)
        first, second = st.columns(2)
        with first:
            st.subheader("Skills found in both")
            st.write(", ".join(matched) if matched else "No direct matches found.")
        with second:
            st.subheader("Skills in the job post not detected")
            st.write(", ".join(missing) if missing else "No obvious skill gaps.")
        st.subheader("A few things to review")
        suggestions = [f"Add evidence for **{skill}** only if you genuinely have that skill." for skill in missing[:10]]
        st.markdown("\n".join(f"- {item}" for item in suggestions) or "- Keep role-specific keywords consistent with your real experience.")
        st.warning("This is a simple keyword comparison, not a real ATS score or a promise of shortlisting. Only add a skill to your resume if you can genuinely support it.")
        report = f"JOB MATCH REPORT\nMatch: {score}%\nMatched: {', '.join(matched)}\nJD skills not detected: {', '.join(missing)}\n"
        st.download_button("Download report", report, file_name="job_match_report.txt")
