# 🎯 AI Interview Coach

**Intelligent Mock Interview and Performance Evaluation System**

AI Interview Coach is a full-stack web application that helps students and job seekers prepare for
technical interviews. It runs realistic mock interviews across seven job roles, evaluates every answer
with an AI-driven scoring engine (grammar, keyword coverage, semantic similarity, completeness), and
produces detailed, downloadable PDF performance reports.

---

## ✨ Features

### Core
- **Authentication** — Register, login, logout, bcrypt password hashing, session management.
- **Dashboard** — Interview stats, average/best score, score trend chart, role-wise performance chart.
- **Mock Interview Engine** — 7 job roles × 3 difficulty levels (+ Mixed), 10 questions per interview,
  per-question timer, live progress bar, previous/next navigation.
- **150+ Question Bank** — Curated interview questions (SQLite) each with role, difficulty, question,
  ideal answer, and keywords.
- **AI Evaluation** — Every answer is scored on:
  - Grammar (rule-based heuristic checks)
  - Keyword match (stopword-aware keyword/phrase matcher)
  - Semantic similarity (TF-IDF + cosine similarity against the ideal answer)
  - Completeness (answer depth vs. ideal answer length)
  - Overall weighted score, with strengths, weaknesses, missing keywords, and suggestions
- **Downloadable PDF Reports** — Full interview report generated with ReportLab: overall score,
  question-wise breakdown, metric averages, performance level.
- **Admin Panel** — Admin login, manage users, add/edit/delete questions, view all interview results,
  analytics dashboard with charts.
- **User Profile** — Editable name & profile picture, interview history, best score, strongest/weakest
  topics derived from keyword performance.

### Bonus
- 🔥 **Daily Streak** tracking
- 🏆 **Leaderboard** ranked by average score
- 🎖️ **Achievements / Badges** (first interview, 5/10 interviews completed, top scorer)
- 📄 **Resume Upload** — Upload a PDF/TXT resume; the app parses it and recommends a job role to
  practice for based on detected skills
- 🏢 **Company-specific interview mode** — Tag a session with a target company (Google, Microsoft,
  Amazon, Infosys, TCS, Wipro, Accenture)

### UI/UX
- Modern, startup-style interface with a persistent sidebar
- **Dark mode / light mode** toggle (saved in `localStorage`)
- Glassmorphism cards, gradient accents, smooth hover/fade animations
- Fully responsive (mobile, tablet, desktop) with a collapsible sidebar
- Chart.js-powered dashboards and progress bars

---

## 🧠 How the AI Works

This project targets a **fully offline, self-contained** evaluation engine — no external model
downloads or third-party API calls are required at runtime:

| Requested capability | Implementation used here | Why |
|---|---|---|
| Semantic similarity | **TF-IDF vectorization + cosine similarity** (scikit-learn) | Sentence-Transformers requires downloading a model from Hugging Face at runtime, which needs open internet access. TF-IDF + cosine similarity is a well-established, dependency-light way to approximate semantic overlap between a user's answer and the ideal answer, entirely offline. |
| Keyword extraction / matching | **Custom stopword-filtering tokenizer + lightweight stemmer** | spaCy's language models (e.g. `en_core_web_sm`) also require an external download. The custom matcher normalizes tokens, strips common suffixes, and matches single- and multi-word keyword phrases against the candidate's answer. |
| Grammar scoring | **Rule-based heuristics** (capitalization, sentence terminators, repeated words, filler words, run-on sentences, punctuation spacing, fragment detection) | LanguageTool normally runs as a bundled Java server or calls a hosted API, both of which need network access this environment doesn't have. The rule-based checker still surfaces real, actionable grammar issues. |
| Completeness | **Length-ratio heuristic** against the ideal answer's content-word count | Rewards answers with appropriate depth without requiring an LLM call. |
| Overall score | Weighted average: `Grammar 15% + Keywords 30% + Similarity 35% + Completeness 20%` | Weighted to emphasize conceptual correctness (similarity + keywords) over pure surface form. |

> If you deploy this outside a network-restricted sandbox, you can swap in real
> `sentence-transformers`, `spacy` (with a downloaded model), and `language_tool_python` by replacing
> the functions in `utils/ai_engine.py` — the rest of the app (routes, database schema, templates)
> doesn't need to change, since they all consume the same `evaluate_answer()` return shape.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3 (custom design system), JavaScript, Bootstrap 5, Chart.js |
| Backend | Python 3, Flask (Blueprints) |
| Database | SQLite |
| AI / Data | scikit-learn (TF-IDF, cosine similarity), NumPy, pandas |
| Documents | ReportLab (PDF report generation), pypdf (resume text extraction) |
| Security | bcrypt (password hashing) |

---

## 📁 Folder Structure

```
ai-interview-coach/
├── app.py                     # Flask app factory & entry point
├── config.py                  # App configuration & constants
├── database.py                # SQLite schema + seeding logic
├── requirements.txt
├── data/
│   ├── questions_data.py      # 150+ seeded interview questions
│   └── interview_coach.db     # SQLite database (created on first run)
├── routes/
│   ├── main_routes.py         # Landing page
│   ├── auth_routes.py         # Register / login / logout
│   ├── dashboard_routes.py    # Dashboard + leaderboard
│   ├── interview_routes.py    # Interview flow, evaluation, reports, resume upload
│   ├── profile_routes.py      # Profile view/edit
│   └── admin_routes.py        # Admin panel
├── utils/
│   ├── ai_engine.py           # Grammar / keyword / similarity / completeness scoring
│   ├── pdf_generator.py       # ReportLab PDF report builder
│   ├── resume_parser.py       # Resume text extraction + role suggestion
│   └── decorators.py          # @login_required / @admin_required
├── templates/                 # Jinja2 templates (17 pages)
└── static/
    ├── css/style.css          # Design system (dark/light, glassmorphism, gradients)
    ├── js/main.js              # Theme toggle, timer, word counter
    └── uploads/                # Profile pictures (resumes are parsed then deleted)
```

---

## 🚀 Installation

**Requirements:** Python 3.10+

```bash
# 1. Clone / unzip the project
cd ai-interview-coach

# 2. (Recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize the database (creates schema + seeds 150+ questions + admin account)
python3 database.py

# 5. Run the app
python3 app.py
```

The app will be available at **http://localhost:5000**.

### Default Admin Login
```
Email:    admin@interviewcoach.ai
Password: Admin@123
```
*(Change this immediately if you deploy this beyond local/demo use.)*

---

## 🔭 Future Scope

- Swap TF-IDF similarity for a real embedding model (Sentence-Transformers / OpenAI embeddings) when
  network access to model hosts is available
- Real grammar checking via LanguageTool server or a hosted grammar API
- Voice-based interview mode with speech-to-text
- Live video mock interviews with facial/eye-contact feedback
- Company-specific curated question sets (currently company mode tags the session; questions still draw
  from the general role-based bank)
- Team/recruiter accounts for bulk candidate screening
- Question difficulty auto-calibration based on aggregate user performance

---

## 📄 License

This project is provided for educational purposes. Feel free to fork, modify, and build on it.

---

*Built to look and feel like a real product — not a college assignment. Practice hard, interview well.* 🚀
