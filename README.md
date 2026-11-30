# JobPilot AI – Smart Job Application Tracker

A Django web app that helps job seekers track applications, interview dates and follow-ups in one place, and uses AI to compare a job description with their resume.

Built for the CloudCosmos "Clone & Elevate" hiring drive. Inspired by Tsenta (Y Combinator).

---

## Problem Statement

Job seekers apply to many companies and lose track of application stages, interview dates and follow-ups. Spreadsheets get messy, and it is hard to tell which skills a job needs and how well your resume matches.

## Solution Summary

JobPilot AI is a simple, organized workspace. You save each application with its stage, dates and job description. For any application you can paste your resume and run an AI analysis that returns a match score, the skills the job needs, the skills you already have, your gaps, and practical tips.

![Analysis result](screenshots/analysis.png)

---

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** Django templates, HTML, CSS
- **Database:** SQLite
- **LLM / AI Model:** Google Gemini API (`google-genai` SDK)
- **Configuration:** python-dotenv (API key stored in a `.env` file)
- **Version Control:** Git + GitHub

---

## Project Structure

```
JobPilot-AI/
├── config/                 # Django project settings and root URLs
├── tracker/                # Main app
│   ├── models.py           # Application model (stages, dates, notes)
│   ├── forms.py            # Add/edit form
│   ├── views.py            # List, add, edit, delete, and analyze views
│   ├── urls.py
│   ├── ai.py               # Gemini analysis + keyword-match fallback
│   └── templates/tracker/  # HTML templates
├── screenshots/            # README images
├── manage.py
├── requirements.txt
└── README.md
```

---

## Setup & Run Instructions

```bash
# 1. Clone the repository
git clone https://github.com/Yashaswini194/JobPilot-AI.git
cd JobPilot-AI

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your Gemini API key (free key from https://aistudio.google.com)
#    Create a file named .env in the project root with these lines:
#    GEMINI_API_KEY=your_key_here
#    GEMINI_MODEL=gemini-3.5-flash-lite
#    GEMINI_FALLBACK_MODEL=gemini-3.5-flash

# 5. Create the database and run the app
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000 in your browser.

**How to use:** click "Add application", paste the job description, save, then click "Analyze" on that row, paste your resume text and click "Analyze with AI".

---

## Deployment

Not deployed. The app runs locally using the setup steps above.

---

## Demo Video

**YouTube Link:** https://youtu.be/your-demo-link

---

## Features Implemented

- Save job applications with company, role, link, dates, job description and notes
- Track stages: Applied, Assessment, Interview, Offer, Rejected, with a filter and a count for each stage
- Follow-up dates, with overdue follow-ups highlighted in red
- AI job description analyzer: match score, required skills, matched skills, gaps and tips
- Automatic fallback to basic keyword matching if the AI service is busy or slow, so the user always gets a result

---

## Technical Architecture

- Browser sends a request to a Django view
- Application data is stored in SQLite through the Django ORM
- On "Analyze", the view sends the saved job description and the pasted resume to `tracker/ai.py`
- `ai.py` asks Gemini for a JSON result (with a 20-second timeout, then a backup model)
- If both models fail, `ai.py` returns a basic keyword-based result with a note that the AI was unavailable
- The result is shown in the analyze page

---

## Known Limitations

- Single-user app: there is no login, so all data is shared on one instance
- Resume is pasted as text each session (kept in the browser session only); PDF upload is not supported
- AI output can be inaccurate and should be reviewed by the user
- The fallback keyword matcher only knows about 55 common technical skills
- Follow-up reminders are visual highlights only; there are no email or push notifications
- Depends on the Gemini API, which can be slow or rate-limited on the free tier
- No automated tests yet

---

## References / AI Tools Used

- [Django](https://www.djangoproject.com/)
- [Google Gemini API](https://ai.google.dev/) via the [google-genai SDK](https://pypi.org/project/google-genai/): used at runtime for the job description analysis
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- Claude (Anthropic): used as an AI coding assistant for guidance and code drafting while building this project
- Product inspiration: Tsenta (Y Combinator)

---

## Acknowledgements

Thanks to the CloudCosmos team for the hiring drive and problem statement.
