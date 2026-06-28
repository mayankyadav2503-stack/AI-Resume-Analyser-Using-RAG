import importlib.util
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(PROJECT_ROOT)

spec = importlib.util.spec_from_file_location("resume_analysis", os.path.join(PROJECT_ROOT, "src", "resume_analysis.py"))
resume_analysis = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = resume_analysis
spec.loader.exec_module(resume_analysis)

import streamlit as st
from src.document_loader import load_pdf
from src.chunking import create_chunks
from src.vectordb import create_vectorstore
from src.retriever import retrieve_documents
from src.llm import generate_answer
from resume_analysis import (
    analyze_resume,
    detailed_insights,
    interview_prep_tips,
    improvement_agent,
    quick_review,
    generate_recruiter_summary,
)
from src.assistant import assistant_reply

st.set_page_config(page_title="AI Resume Analyser", page_icon="📄", layout="wide")
st.markdown(
    """
    <style>
    .block-container { padding-top: 2rem; }
    .stApp { background: linear-gradient(135deg, #0f172a 0%, #111827 100%); color: white; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📄 AI Resume Analyser")
st.caption("A professional, advanced resume intelligence workspace for recruiters, hiring teams, and job seekers.")

with st.sidebar:
    st.header("Workspace")
    uploaded_file = st.file_uploader("Upload a resume PDF", type=["pdf"])
    target_role = st.text_input("Target role", placeholder="e.g. Data Scientist")
    analysis_mode = st.radio("Analysis mode", ["Quick Review", "Detailed Insights", "Interview Prep"])
    st.markdown("---")
    st.info("Tip: Upload a resume to unlock ATS score, keyword analysis, role matching, and smart Q&A.")

vector_db = None

if uploaded_file:
    save_path = os.path.join(os.getcwd(), uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    docs = load_pdf(save_path)
    chunks = create_chunks(docs)
    vector_db = create_vectorstore(chunks, None)

    resume_text = "\n".join([doc.page_content for doc in docs])
    analysis = analyze_resume(resume_text, target_role)

    st.success("Resume processed successfully.")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("ATS Score", f"{analysis['ats_score']}%")
    with col2:
        st.metric("Role Match", f"{analysis['job_match']}%")
    with col3:
        st.metric("Word Count", analysis['word_count'])
    with col4:
        st.metric("Estimated Pages", analysis['estimated_pages'])

    st.markdown("### Key Insights")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Resume Summary", "Skills & Recommendations", "AI Improvement Agent", "AI Assistant", "Ask the Resume"])

    recruiter_summary = generate_recruiter_summary(analysis)
    st.markdown("#### Recruiter Summary")
    st.write(recruiter_summary)
    if st.button("Export summary"):
        st.download_button(
            label="Download summary",
            data=recruiter_summary,
            file_name="recruiter_summary.txt",
            mime="text/plain",
        )

    with tab1:
        st.subheader("Quick Review")
        for item in quick_review(analysis):
            st.write(f"- {item}")

        st.subheader("Detailed Insights")
        for item in detailed_insights(analysis):
            st.write(f"- {item}")

        if analysis_mode == "Interview Prep":
            st.subheader("Interview Prep Tips")
            for tip in interview_prep_tips(analysis):
                st.write(f"- {tip}")

    with tab2:
        st.subheader("Detected Skills")
        if analysis['skills']:
            st.write(", ".join(analysis['skills']))
        else:
            st.info("No obvious skills detected from the uploaded resume.")

        st.subheader("Recommended Skills to Add")
        if analysis['missing_skills']:
            st.write(", ".join(analysis['missing_skills']))
        else:
            st.write("Your resume already contains strong role-aligned skills.")

        st.subheader("Recommendations")
        for rec in analysis['recommendations']:
            st.write(f"- {rec}")

    with tab3:
        agent = improvement_agent(analysis)
        st.subheader(agent['headline'])
        st.write(agent['summary'])
        st.write("#### Improvement Actions")
        for improvement in agent['improvement_bullets']:
            st.write(f"- {improvement}")

    with tab4:
        st.subheader("AI Assistant")
        user_query = st.text_area("Ask your assistant for resume improvements, skills advice, or interview prep")
        if user_query:
            assistant = assistant_reply(analysis, user_query)
            st.subheader(assistant["title"])
            st.write(assistant["response"])
            if assistant["bullets"]:
                st.write("#### Suggestions")
                for bullet in assistant["bullets"]:
                    st.write(f"- {bullet}")

    with tab5:
        st.subheader("Direct resume query")
        resume_query = st.text_area("Ask anything specific about the uploaded resume")
        if resume_query:
            retrieve_docs = retrieve_documents(vector_db, resume_query)
            context = "\n".join([doc.page_content for doc in retrieve_docs])
            answer = generate_answer(context, resume_query)
            st.write(answer)

            st.subheader("Relevant Snippets")
            for doc in retrieve_docs[:3]:
                st.write(doc.page_content[:300].replace("\n", " "))
                st.write("---")

else:
    st.info("Upload a PDF resume to start the analysis dashboard.")

