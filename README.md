# 🎯 AI Interview Coach

### Intelligent Mock Interview & AI-Powered Performance Evaluation System

<p align="center">

**Practice Smarter • Analyze Better • Interview with Confidence 🚀**

</p>

<p align="center">

A full-stack AI-powered interview preparation platform that simulates technical interviews, evaluates candidate answers, identifies weaknesses, and provides actionable performance insights.

</p>

---

## 🌌 Overview

**AI Interview Coach** is an intelligent mock interview platform built to help students and job seekers prepare for technical interviews in a structured and measurable way.

Unlike traditional interview practice systems that simply display questions, AI Interview Coach evaluates every response using multiple AI/NLP-inspired techniques:

* 📝 Grammar Analysis
* 🔑 Keyword Coverage
* 🧠 Semantic Similarity
* 📚 Answer Completeness
* 📊 Performance Scoring
* 💡 Personalized Feedback

After completing an interview, users receive a detailed performance analysis and can generate a **professional downloadable PDF report**.

> **Practice → Analyze → Improve → Repeat → Get Interview Ready. 🚀**

---

# ✨ Features

## 🔐 Authentication System

Secure user authentication with:

* Register
* Login
* Logout
* Session management
* bcrypt password hashing
* Protected routes
* Admin authentication

---

# 🎤 Mock Interview Engine

The platform supports **7 technical job roles**.

| Role                  | Available Levels     |
| --------------------- | -------------------- |
| 💻 Software Engineer  | Easy / Medium / Hard |
| ☕ Java Developer      | Easy / Medium / Hard |
| 🐍 Python Developer   | Easy / Medium / Hard |
| 🤖 AI/ML Engineer     | Easy / Medium / Hard |
| 📊 Data Analyst       | Easy / Medium / Hard |
| 🎨 Frontend Developer | Easy / Medium / Hard |
| ⚙️ Backend Developer  | Easy / Medium / Hard |

### Interview Modes

🟢 **Easy**
🟡 **Medium**
🔴 **Hard**
🔀 **Mixed**

Each interview contains:

* 10 questions
* Question timer
* Live progress bar
* Previous / Next navigation
* Answer submission
* Automatic evaluation
* Final performance report

---

# 📚 Interview Question Bank

The application contains **150+ curated technical interview questions**.

Each question includes:

```text
Role
Difficulty
Question
Ideal Answer
Keywords
```

This structured question bank allows the evaluation engine to compare candidate answers against expected concepts.

---

# 🧠 AI Evaluation Engine

The core of the platform is the **Answer Evaluation Engine**.

Every submitted answer is evaluated using four major metrics.

| Metric          |   Weight | Purpose                             |
| --------------- | -------: | ----------------------------------- |
| 📝 Grammar      |      15% | Evaluates language quality          |
| 🔑 Keywords     |      30% | Checks important technical concepts |
| 🧠 Similarity   |      35% | Measures similarity to ideal answer |
| 📚 Completeness |      20% | Evaluates answer depth              |
| **Total**       | **100%** | **Final performance score**         |

### Evaluation Output

The system provides:

* ✅ Overall score
* 📝 Grammar score
* 🔑 Keyword score
* 🧠 Similarity score
* 📚 Completeness score
* 💪 Strengths
* ⚠️ Weaknesses
* 🔍 Missing keywords
* 💡 Suggestions
* 📖 Ideal answer

---

# ⚡ Offline AI Architecture

A major design goal of this project is to keep the core evaluation engine **self-contained and offline-friendly**.

No external AI API is required during runtime for the core evaluation process.

---

## 🧠 Semantic Similarity

The system uses:

**TF-IDF + Cosine Similarity**

to compare the candidate's response against the ideal answer.

This provides a lightweight and dependency-friendly method for measuring textual similarity.

---

## 🔑 Keyword Matching

A custom keyword matching pipeline performs:

* Token normalization
* Stopword filtering
* Lightweight stemming
* Single-word matching
* Multi-word phrase matching

This helps identify whether important technical concepts are included in the candidate's answer.

---

## 📝 Grammar Analysis

A rule-based grammar engine detects common issues such as:

* Capitalization mistakes
* Repeated words
* Filler words
* Run-on sentences
* Punctuation spacing
* Sentence fragments
* Missing sentence terminators

---

## 📚 Completeness Analysis

The system compares the candidate answer's content depth with the ideal answer.

This helps distinguish between:

> **Short but incomplete answers**

and

> **Detailed answers that cover the expected concepts.**

---

# 📊 Performance Analytics

The dashboard provides an overview of interview progress.

### Analytics Include

* 🎯 Average score
* 🏆 Best score
* 📈 Score trends
* 💼 Role-wise performance
* 📚 Interview history
* 📊 Question performance
* 🔥 Practice streak
* 🏅 Achievements

---

# 🔥 Gamification

Interview preparation becomes more engaging through a lightweight achievement system.

### 🔥 Daily Streak

Track consecutive interview practice days.

### 🏆 Leaderboard

Users can compare their average performance.

### 🎖️ Achievement Badges

Examples:

* 🥇 First Interview
* 🏅 5 Interviews Completed
* 🏆 10 Interviews Completed
* 👑 Top Scorer

---

# 📄 Resume-Based Role Recommendation

Users can upload a **PDF or TXT resume**.

The application extracts the resume text and detects relevant skills.

### Processing Flow

```text
       RESUME
          │
          ▼
    TEXT EXTRACTION
          │
          ▼
     SKILL DETECTION
          │
          ▼
      ROLE MATCHING
          │
          ▼
 RECOMMENDED INTERVIEW
```

This allows users to select an interview role based on their existing skills.

---

# 🏢 Company Interview Mode

The system supports company-focused interview sessions.

### Supported Companies

* Google
* Microsoft
* Amazon
* Infosys
* TCS
* Wipro
* Accenture

The selected company is associated with the interview session, allowing users to organize and track company-oriented preparation.

> **Note:** Company mode currently tags the interview session; the question bank remains primarily role-based.

---

# 📑 Professional PDF Reports

After completing an interview, users can generate a downloadable performance report.

### Report Contains

* Overall score
* Question-wise evaluation
* Grammar performance
* Keyword performance
* Similarity performance
* Completeness performance
* Performance level
* Strengths
* Weaknesses
* Improvement suggestions

---

# 🛡️ Admin Control Center

Administrators have access to a dedicated management panel.

## 👥 User Management

* View registered users
* Monitor interview activity
* Review performance

## 📚 Question Management

* Add questions
* Edit questions
* Delete questions
* Assign job roles
* Set difficulty
* Add ideal answers
* Define keywords

## 📊 Admin Analytics

* Interview statistics
* User performance
* Result monitoring
* Question bank management

---

# 🎨 Futuristic UI / UX

The application follows a modern startup-inspired interface.

### Design System

🌑 Dark Mode
☀️ Light Mode
🪟 Glassmorphism
🌈 Gradient accents
✨ Smooth animations
📱 Responsive design
📊 Interactive charts
🎯 Progress indicators
🧭 Persistent sidebar
💾 Local theme persistence

### Responsive Design

Designed to work across:

* 💻 Desktop
* 📱 Mobile
* 📲 Tablet

---

# 🏗️ System Architecture

```text
                         ┌───────────────────┐
                         │       USER        │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │   WEB INTERFACE   │
                         │ HTML / CSS / JS   │
                         └─────────┬─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │      FLASK        │
                         │   APPLICATION     │
                         └─────────┬─────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
              ▼                    ▼                    ▼
       ┌─────────────┐      ┌─────────────┐      ┌─────────────┐
       │   SQLite    │      │ AI ENGINE   │      │   RESUME    │
       │  Database   │      │             │      │   PARSER    │
       └─────────────┘      └──────┬──────┘      └─────────────┘
                                   │
                         ┌─────────┼─────────┐
                         │         │         │
                         ▼         ▼         ▼
                      Grammar  Keywords  Similarity
                         │         │         │
                         └─────────┼─────────┘
                                   │
                                   ▼
                         ┌───────────────────┐
                         │ PERFORMANCE ENGINE│
                         └─────────┬─────────┘
                                   │
                     ┌─────────────┴─────────────┐
                     ▼                           ▼
              ┌─────────────┐             ┌─────────────┐
              │  ANALYTICS  │             │ PDF REPORT  │
              └─────────────┘             └─────────────┘
```

---

# 🛠️ Technology Stack

| Layer               | Technology              |
| ------------------- | ----------------------- |
| Frontend            | HTML5, CSS3, JavaScript |
| UI Framework        | Bootstrap 5             |
| Charts              | Chart.js                |
| Backend             | Python 3                |
| Framework           | Flask                   |
| Architecture        | Flask Blueprints        |
| Database            | SQLite                  |
| Machine Learning    | scikit-learn            |
| Data Processing     | pandas                  |
| Numerical Computing | NumPy                   |
| NLP                 | Custom NLP Pipeline     |
| PDF Generation      | ReportLab               |
| Resume Parsing      | pypdf                   |
| Security            | bcrypt                  |
| Templating          | Jinja2                  |

---

# 📁 Project Structure

```text
ai-interview-coach/
│
├── app.py
├── config.py
├── database.py
├── requirements.txt
│
├── data/
│   ├── questions_data.py
│   └── interview_coach.db
│
├── routes/
│   ├── main_routes.py
│   ├── auth_routes.py
│   ├── dashboard_routes.py
│   ├── interview_routes.py
│   ├── profile_routes.py
│   └── admin_routes.py
│
├── utils/
│   ├── ai_engine.py
│   ├── pdf_generator.py
│   ├── resume_parser.py
│   └── decorators.py
│
├── templates/
│   └── ...
│
└── static/
    ├── css/
    │   └── style.css
    │
    ├── js/
    │   └── main.js
    │
    └── uploads/
```

---

# 🚀 Installation

## Prerequisites

Make sure you have:

* Python **3.10+**
* pip
* Git

---

## 1️⃣ Clone Repository

```bash
git clone https://github.com/DharaneeshwaranM/ai-interview-coach.git
cd ai-interview-coach
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Initialize Database

```bash
python database.py
```

This initializes:

* SQLite database
* Database tables
* 150+ interview questions
* Default administrator account

---

## 5️⃣ Run Application

```bash
python app.py
```

Open your browser:

```text
http://localhost:5000
```

---

# 🔑 Default Admin Account

```text
Email    : admin@interviewcoach.ai
Password : Admin@123
```

> ⚠️ **Security:** Change the default administrator password before deploying the application publicly.

---

# 📊 Performance Levels

```text
90 – 100  →  🏆 EXCELLENT
75 – 89   →  🥇 GOOD
50 – 74   →  🟡 AVERAGE
0  – 49   →  🔴 NEEDS IMPROVEMENT
```

---

# 📸 Screenshots

Create a `docs` folder and add screenshots of your application.

```text
docs/
│
├── landing-page.png
├── login.png
├── dashboard.png
├── interview.png
├── evaluation.png
├── analytics.png
├── profile.png
├── admin-panel.png
└── pdf-report.png
```

Then display them in the README:

```markdown
![Dashboard](docs/dashboard.png)
```

### Recommended Showcase Screenshots

1. 🏠 Landing Page
2. 📊 Dashboard
3. 🎤 Interview Screen
4. 🧠 AI Evaluation Result
5. 📈 Analytics
6. 🛡️ Admin Panel
7. 📄 PDF Report

---

# 🎯 Project Highlights

```text
⚡ Full-Stack AI Application
🧠 NLP-Based Answer Evaluation
🎤 Technical Mock Interviews
📊 Performance Analytics
📄 Automated PDF Reports
📚 150+ Interview Questions
🔥 Daily Practice Streak
🏆 Leaderboard
🎖️ Achievement System
📄 Resume-Based Role Recommendation
🏢 Company Interview Mode
🌑 Futuristic Responsive UI
🔐 Secure Authentication
💻 Offline AI Evaluation
```

---

# 💡 Why This Project?

Traditional interview preparation usually follows:

```text
Question
   ↓
Answer
   ↓
Next Question
```

AI Interview Coach introduces an intelligent feedback loop:

```text
              QUESTION
                  ↓
                ANSWER
                  ↓
           ┌──────────────┐
           │ AI EVALUATION│
           └───────┬──────┘
                   ↓
        ┌──────────┼──────────┐
        ↓          ↓          ↓
     Grammar    Keywords   Similarity
        │          │          │
        └──────────┼──────────┘
                   ↓
             Completeness
                   ↓
             OVERALL SCORE
                   ↓
          PERSONALIZED FEEDBACK
                   ↓
           PERFORMANCE REPORT
                   ↓
              IMPROVEMENT
                   ↓
              PRACTICE AGAIN
```

> **Don't just practice interviews. Measure your performance. Understand your weaknesses. Improve every attempt. 🚀**

---

# 🔮 Future Roadmap

## Phase 2 — Advanced AI

* 🤖 Sentence-Transformer embeddings
* 🧠 LLM-powered evaluation
* ✍️ Advanced grammar correction
* 🎯 Personalized AI coaching

## Phase 3 — Voice Intelligence

* 🎙️ Speech-to-text
* 🗣️ Pronunciation analysis
* ⚡ Speaking-speed analysis
* 🎤 Voice confidence analysis

## Phase 4 — Video Intelligence

* 🎥 Live video interviews
* 👁️ Eye-contact detection
* 😊 Facial-expression analysis
* 🧍 Body-language analysis

## Phase 5 — Recruitment Platform

* 🏢 Recruiter accounts
* 👥 Candidate management
* 📋 Automated screening
* 📊 Recruitment analytics
* 🧑‍💼 Team dashboards

## Phase 6 — Adaptive AI Interviews

Automatically adjust interview difficulty based on:

* Previous performance
* Weak topics
* Strong topics
* Answer quality
* Historical scores

---

# 🔐 Privacy & Security

The core evaluation system is designed to work locally without requiring external AI APIs.

The offline evaluation engine handles:

* Grammar scoring
* Keyword matching
* Similarity calculation
* Completeness analysis

This makes the project suitable for:

🎓 Academic demonstrations
💻 Local development
🧪 AI/ML experimentation
🔒 Privacy-focused environments
🌐 Network-restricted environments

---

# 📌 Project Status

**🟢 Active Development**

The current version provides a complete foundation for AI-assisted technical interview preparation.

Future versions will introduce more advanced AI, voice analysis, video intelligence, and adaptive interview capabilities.

---

# 📜 License

This project is developed for **educational and academic purposes**.

You are free to:

* Fork the repository
* Modify the source code
* Add new features
* Improve the AI engine
* Extend the question database

---

# 👨‍💻 Developer

<div align="center">

## **Dharaneeshwaran M**

### Computer Science and Engineering

### Artificial Intelligence and Machine Learning

**AI/ML • Full-Stack Development • Intelligent Systems**

---

### 🔗 Connect With Me

<a href="https://github.com/DharaneeshwaranM">
<img src="https://img.shields.io/badge/GitHub-DharaneeshwaranM-181717?style=for-the-badge&logo=github" />
</a>

<a href="https://www.linkedin.com/in/dharaneesh-waran-55212236a/">
<img src="https://img.shields.io/badge/LinkedIn-Dharaneeshwaran%20M-0A66C2?style=for-the-badge&logo=linkedin" />
</a>

<a href="mailto:dharaneeshwaran091@gmail.com">
<img src="https://img.shields.io/badge/Email-dharaneeshwaran091%40gmail.com-EA4335?style=for-the-badge&logo=gmail" />
</a>

---

### 🚀 Built by **Dharaneeshwaran M**

**Practice Hard • Analyze Smarter • Interview Better**

⭐ **If you found this project useful, consider giving it a star!**

</div>

---
