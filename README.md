# AI Resume Analyzer

AI Resume Analyzer is a full-stack web application that evaluates how well a resume matches a given job description. The system analyzes textual overlap between resume content and job requirements to generate a match score and highlight missing keywords.

## 🚀 Features
- Resume and job description analysis
- AI-based keyword matching
- Match percentage calculation
- Identification of missing skills/keywords
- Client-ready UI for interaction
- RESTful backend APIs

## 🧠 How It Works
1. User pastes resume content and job description into the UI.
2. The frontend sends the data to a FastAPI backend.
3. The backend processes text using AI-based keyword matching logic.
4. The system returns:
   - Match score (%)
   - Missing keywords
5. Results are rendered dynamically on the UI.

## 🛠 Tech Stack
- **Backend**: Python, FastAPI
- **Database**: SQLite, SQLAlchemy ORM
- **AI Logic**: Keyword-based NLP analysis
- **Frontend**: HTML, CSS, JavaScript
- **Tools**: Git, GitHub, Virtual Environment

## ▶️ Run Locally

```bash
git clone https://github.com/paboAYUSHI/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
