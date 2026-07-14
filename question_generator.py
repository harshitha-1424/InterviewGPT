from groq import Groq
import os
import random
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_questions(resume_text, category):

    session_id = random.randint(10000, 99999)

    prompts = {

        "Technical": f"""
You are a senior technical interviewer.

Interview Session ID:
{session_id}

Analyze the candidate resume below.

Resume:
{resume_text}

Generate 5 unique technical interview questions.

Focus on:
- Programming languages
- Frameworks
- Libraries
- Databases
- Tools
- Technologies
- Skills mentioned in the resume

Rules:
- Questions must be based only on the resume.
- Create different questions for every interview session.
- Avoid repeating common questions.
- Do not ask HR or behavioral questions.
- Return only numbered questions.
""",

        "Projects": f"""
You are a senior software engineer interviewer.

Interview Session ID:
{session_id}

Analyze the candidate resume below.

Resume:
{resume_text}

Generate 5 unique project-based interview questions.

Focus on:
- Project architecture
- Technologies used
- Implementation details
- Challenges faced
- Design decisions
- Improvements

Rules:
- Questions must relate to projects mentioned in the resume.
- Create different questions every time.
- Avoid repeating previous questions.
- Return only numbered questions.
""",

        "Behavioral": f"""
You are an experienced behavioral interviewer.

Interview Session ID:
{session_id}

Analyze the candidate resume below.

Resume:
{resume_text}

Generate 5 unique behavioral interview questions.

Focus on:
- Teamwork
- Leadership
- Problem solving
- Communication
- Learning ability
- Handling challenges

Rules:
- Create different questions every interview session.
- Avoid repeating questions.
- Return only numbered questions.
""",

        "HR": f"""
You are an HR interviewer.

Interview Session ID:
{session_id}

Analyze the candidate resume below.

Resume:
{resume_text}

Generate 5 unique HR interview questions.

Focus on:
- Introduction
- Career goals
- Strengths
- Weaknesses
- Motivation
- Internship experience

Rules:
- Create different questions every interview session.
- Avoid repeating questions.
- Return only numbered questions.
"""
    }


    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "system",
                "content": "You are an expert interviewer who creates unique interview questions."
            },
            {
                "role": "user",
                "content": prompts[category]
            }
        ],

        temperature=0.9,
        top_p=0.95,
        max_tokens=800
    )


    result = response.choices[0].message.content.strip()


    questions = []

    for line in result.split("\n"):

        line = line.strip()

        if line:

            line = line.lstrip("0123456789.- ")

            questions.append(line)


    return questions