import re

SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "C++",
    "C#",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Angular",
    "Node.js",
    "MongoDB",
    "MySQL",
    "PostgreSQL",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "NLP",
    "Generative AI",
    "RAG",
    "LangChain",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Streamlit",
    "Django",
    "Flask",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure",
    "Power BI",
    "Tableau",
    "DBMS",
    "OOP",
    "Data Structures",
    "Algorithms"
]


def extract_skills(text):

    found = []

    text = text.lower()

    for skill in SKILLS:

        skill_lower = skill.lower()

        pattern = r"\b" + re.escape(skill_lower) + r"\b"

        if re.search(pattern, text):
            found.append(skill)

    return found