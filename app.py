import streamlit as st
import tempfile

from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from question_generator import generate_questions
from evaluator import evaluate_answer


def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


st.set_page_config(
    page_title="InterviewGPT",
    page_icon="🤖",
    layout="wide"
)

load_css()

with st.sidebar:
    st.markdown(
        """
        <h2 style="color:#2563eb;text-align:center;">
        🤖 InterviewGPT
        </h2>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.subheader("📌 Interview Details")
    st.write("🎯 AI Resume Based Interview")
    st.write("📄 Resume Analysis")
    st.write("🧠 AI Evaluation")

    st.markdown("---")

    st.subheader("Interview Rounds")
    st.info(
        "💻 Technical\n\n📂 Projects\n\n🧠 Behavioral\n\n👤 HR"
    )

    st.markdown("---")
    st.caption("Powered by Groq + RAG")

st.markdown(
    """
    <h1 style="
    text-align:center;
    color:#1d4ed8;
    ">
    🤖 InterviewGPT
    </h1>

    <p style="
    text-align:center;
    font-size:20px;
    color:#64748b;
    ">
    AI-Powered Resume Based Interview Assistant
    </p>
    """,
    unsafe_allow_html=True
)

if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "feedback" not in st.session_state:
    st.session_state.feedback = None

if "interview_completed" not in st.session_state:
    st.session_state.interview_completed = False

if "category" not in st.session_state:
    st.session_state.category = ""

st.markdown("---")

resume = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if resume:
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp:
        tmp.write(resume.read())
        resume_path = tmp.name

    resume_text = extract_resume_text(resume_path)
    st.session_state.resume_text = resume_text

    st.success("Resume Uploaded Successfully")

    with st.expander("Resume Preview"):
        st.write(resume_text[:2000])

    skills = extract_skills(resume_text)

    st.subheader("Detected Skills")

    skills_html = ""
    for skill in skills:
        skills_html += f"""
        <span class="skill-badge">
        {skill}
        </span>
        """

    st.markdown(skills_html, unsafe_allow_html=True)
    st.markdown("---")

    st.header("Select Interview Round")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        technical = st.button("💻 Technical", use_container_width=True)

    with col2:
        projects = st.button("📂 Projects", use_container_width=True)

    with col3:
        behavioral = st.button("🧠 Behavioral", use_container_width=True)

    with col4:
        hr = st.button("👤 HR", use_container_width=True)

    category = None
    if technical:
        category = "Technical"
    elif projects:
        category = "Projects"
    elif behavioral:
        category = "Behavioral"
    elif hr:
        category = "HR"

    if category:
        st.session_state.category = category

        with st.spinner("Generating Questions..."):
            st.session_state.questions = generate_questions(
                resume_text,
                category
            )
            st.session_state.current_question = 0
            st.session_state.feedback = None

if st.session_state.questions:
    total = len(st.session_state.questions)
    current = st.session_state.current_question + 1

    st.markdown(
        f"""
        <div class="progress-container">
        <div class="progress-bar"
        style="width:{(current/total)*100}%">
        </div>
        </div>

        <h4>
        Question {current}/{total}
        </h4>
        """,
        unsafe_allow_html=True
    )

    question = st.session_state.questions[st.session_state.current_question]

    st.header("🎤 Interview Question")
    st.info(question)

    answer = st.text_area("Your Answer", height=200)

    left, mid, right = st.columns([1, 3, 1])

    with left:
        evaluate = st.button("📊 Evaluate Answer", use_container_width=True)

    with right:
        next_question = st.button("➡️ Next Question", use_container_width=True)

    if evaluate:
        if answer.strip() == "":
            st.warning("Please enter your answer")
        else:
            with st.spinner("Evaluating..."):
                st.session_state.feedback = evaluate_answer(
                    question,
                    answer
                )

    

        feedback = st.session_state.feedback

        scores = {
            "Overall Score": "N/A",
            "Technical Score": "N/A",
            "Communication Score": "N/A",
            "Confidence Score": "N/A"
        }

        for line in feedback.split("\n"):
            for key in scores:
                if key in line:
                    scores[key] = line.split(":")[-1].strip()

        c1, c2, c3, c4 = st.columns([1, 1, 1, 1])

        c1.metric("⭐ Overall Score", scores["Overall Score"])
        c2.metric("💻 Technical Score", scores["Technical Score"])
        c3.metric("🗣 Communication Score", scores["Communication Score"])
        c4.metric("🎯 Confidence Score", scores["Confidence Score"])

        st.markdown("---")

        if st.session_state.feedback:
            st.markdown(
                """
                <h2 style="
                color:#2563eb;
                font-size:32px;
                font-weight:900;
                ">
                📊 Interview Evaluation
                </h2>
                """,
                unsafe_allow_html=True
            )

        formatted_feedback = feedback.replace(
            "Overall Score:",
            "<h3>⭐ Overall Score</h3>"
        ).replace(
            "Technical Score:",
            "<h3>💻 Technical Score</h3>"
        ).replace(
            "Communication Score:",
            "<h3>🗣 Communication Score</h3>"
        ).replace(
            "Confidence Score:",
            "<h3>🎯 Confidence Score</h3>"
        ).replace(
            "Strengths:",
            "<h3 style='color:#16a34a;'>✅ Strengths</h3>"
        ).replace(
            "Weaknesses:",
            "<h3 style='color:#dc2626;'>⚠️ Weaknesses</h3>"
        ).replace(
            "Missing Concepts:",
            "<h3 style='color:#ea580c;'>📌 Missing Concepts</h3>"
        ).replace(
            "Improved Answer:",
            "<h3 style='color:#2563eb;'>💡 Improved Answer</h3>"
        ).replace(
            "Tips to Improve:",
            "<h3 style='color:#7c3aed;'>🚀 Tips to Improve</h3>"
        ).replace(
            "Final Recommendation:",
            "<h3 style='color:#0891b2;'>🏆 Final Recommendation</h3>"
        )

        st.markdown(
            f"""
            <div class="evaluation-box">
            {formatted_feedback}
            </div>
            """,
            unsafe_allow_html=True
        )

    if next_question:
        if st.session_state.current_question < total - 1:
            st.session_state.current_question += 1
            st.session_state.feedback = None
            st.rerun()
        else:
            st.session_state.interview_completed = True
            st.balloons()
            st.markdown(
                """
                <h1 style="
                text-align:center;
                color:#16a34a;
                font-size:38px;
                ">
                🎉 Interview Completed!
                </h1>
                """,
                unsafe_allow_html=True
            )

            st.success(
                "Congratulations! You have successfully completed the AI Mock Interview."
            )

            st.markdown("### 📋 Interview Summary")

            st.info(
                f"""
✅ Questions Attempted : {total}/{total}

🎯 Interview Round : {st.session_state.category}

📄 Resume Analysis : Completed

🤖 AI Evaluation : Completed

🏆 Status : Successfully Finished
"""
            )

            st.markdown(
                """
### 💡 Keep Practicing

Every interview helps you improve.

Continue practicing different interview rounds to build:

- 💻 Technical Knowledge
- 🗣 Communication Skills
- 🎯 Confidence
- 🚀 Interview Readiness

**Best of luck with your placements! 🌟**
"""
            )

            col1, col2, col3 = st.columns([1, 2, 1])

            with col2:
                if st.button("🔄 Start New Interview", use_container_width=True):
                    st.session_state.questions = []
                    st.session_state.current_question = 0
                    st.session_state.feedback = None
                    st.session_state.category = ""
                    st.session_state.interview_completed = False
                    st.rerun()


st.markdown("---")
st.caption("InterviewGPT | AI Interview Coach")