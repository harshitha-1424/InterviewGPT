# 🤖 InterviewGPT

An AI-powered Resume-Based Mock Interview Assistant built using **Streamlit**, **Groq LLM**, and **Python**. The application analyzes a candidate's resume, extracts relevant skills, generates personalized interview questions, evaluates responses, and provides detailed feedback with suggestions for improvement.

---

## ✨ Features

- 📄 Upload Resume (PDF)
- 🔍 Automatic Resume Parsing
- 🛠️ Skill Extraction
- 🎯 AI-Generated Interview Questions
- 💻 Multiple Interview Rounds
  - Technical
  - Projects
  - Behavioral
  - HR
- 📊 AI-Based Answer Evaluation
- ⭐ Overall, Technical, Communication & Confidence Scores
- ✅ Strengths and Weaknesses Analysis
- 📌 Missing Concepts Detection
- 💡 Improved Answer Suggestions
- 🚀 Tips for Improvement
- 🎉 Interview Summary

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq LLM
- PyPDF2
- Regex
- HTML & CSS

---

## 📂 Project Structure

```
InterviewGPT/
│
├── asset/
│
├── app.py
├── evaluator.py
├── question_generator.py
├── resume_parser.py
├── skill_extractor.py
├── style.css
├── req.txt
├── .env
└── README.md
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/InterviewGPT.git
```

### Go to the project folder

```bash
cd InterviewGPT
```

### Install dependencies

```bash
pip install -r req.txt
```

### Add your Groq API Key

Create a **.env** file.

```env
GROQ_API_KEY=your_api_key_here
```

### Run the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home](asset/home.png)

---

### 📄 Resume Upload

![Resume Upload](asset/upload.png)

---

### 🎤 Interview Question

![Interview Question](asset/interviewques.png)

---

### 📊 AI Evaluation (Overall Scores)

![Evaluation 1](asset/evaluation1.png)

---

### 📊 AI Evaluation (Detailed Feedback)

![Evaluation 2](asset/evaluation2.png)

---

### 📊 AI Evaluation (Recommendations)

![Evaluation 3](asset/evaluation3.png)

---

## 📋 Workflow

1. Upload Resume (PDF)
2. Resume is parsed and skills are extracted.
3. Select an interview round.
4. AI generates resume-based interview questions.
5. Candidate submits answers.
6. AI evaluates the answers.
7. Scores, strengths, weaknesses, missing concepts, improved answers, and recommendations are displayed.

---

## 📈 Future Enhancements

- 🎤 Voice-based Interview
- 🎥 Webcam Integration
- 📄 Download Evaluation Report
- 📊 Performance Analytics Dashboard
- 🌐 Multi-language Support
- 📚 Question History

---

## 👩‍💻 Author

**Empalli Harshitha**

B.Tech CSE (AI & ML)

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub!