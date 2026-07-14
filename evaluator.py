from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def evaluate_answer(question, answer):

    prompt = f"""
You are a Senior Technical Interviewer.

Interview Question:
{question}

Candidate Answer:
{answer}


Evaluate the candidate answer professionally.

IMPORTANT:
Follow this exact format.

Overall Score: X/10

Technical Score: X/10
Give one short explanation.

Communication Score: X/10
Give one short explanation.

Confidence Score: X/10
Give one short explanation based on confidence shown in the answer.


## 4. Strengths
Write exactly 3 bullet points.
Each bullet must be on a separate line.

## 5. Weaknesses
Write exactly 3 bullet points.
Each bullet must be on a separate line.

## 6. Missing Concepts
Write the missing concepts as bullet points.
Each bullet must be on a separate line.

## 7. Improved Answer
Write a professional interview answer as a well-structured paragraph.
Do NOT use bullet points.
The answer should sound like what a candidate would actually say in an interview.

## 8. Tips to Improve
Write exactly 3 bullet points.
Each bullet must be on a separate line.

## 9. Final Recommendation
Choose only one:
- Excellent
- Good
- Average
- Needs Improvement





Rules:
- Judge only based on the candidate answer.
- Do not assume knowledge that was not demonstrated.
- Give constructive feedback.
- Keep the evaluation detailed and professional.
"""


    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",
                "content": """
You are an expert interviewer for software engineering roles.

Your responsibility is to evaluate:
- Technical knowledge
- Communication ability
- Confidence
- Problem solving approach

Provide fair and structured interview feedback.
"""
            },

            {
                "role": "user",
                "content": prompt
            }

        ],

        temperature=0.3,

        max_tokens=1800
    )


    return response.choices[0].message.content.strip()



if __name__ == "__main__":


    question = input(
        "Interview Question:\n"
    )


    answer = input(
        "\nCandidate Answer:\n"
    )


    print(
        evaluate_answer(
            question,
            answer
        )
    )