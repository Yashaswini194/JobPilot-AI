import json
import os
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

TIMEOUT_MS = 20000  # give up on one Gemini call after 20 seconds

PROMPT = """You are a career coach. Compare the job description with the resume.
Return ONLY valid JSON with exactly these keys:
- "required_skills": list of the key skills/tools the job needs
- "matched_skills": list of required skills that appear in the resume
- "missing_skills": list of required skills NOT found in the resume
- "match_score": integer from 0 to 100
- "tips": list of 3 short, practical tips to improve the application

JOB DESCRIPTION:
{job}

RESUME:
{resume}
"""

# Used only when the AI service is unavailable (basic keyword matching).
COMMON_SKILLS = [
    "python", "sql", "mysql", "postgresql", "mongodb", "sqlite", "django",
    "flask", "fastapi", "java", "javascript", "typescript", "react", "node.js",
    "html", "css", "git", "github", "docker", "kubernetes", "aws", "azure",
    "gcp", "linux", "machine learning", "deep learning", "nlp", "tensorflow",
    "pytorch", "pandas", "numpy", "scikit-learn", "power bi", "tableau",
    "excel", "statistics", "data analysis", "data structures", "algorithms",
    "rest api", "c++", "c#", "object-oriented", "agile", "scrum", "testing",
    "debugging", "ci/cd", "generative ai", "llm", "rag", "streamlit",
    "spring boot", "oop",
]


def _has_skill(text, skill):
    pattern = r"(?<![a-z0-9+#.])" + re.escape(skill) + r"(?![a-z0-9+#])"
    return re.search(pattern, text.lower()) is not None


def basic_analysis(job_description, resume_text, reason=""):
    required = [s for s in COMMON_SKILLS if _has_skill(job_description, s)]
    matched = [s for s in required if _has_skill(resume_text, s)]
    missing = [s for s in required if s not in matched]
    score = round(100 * len(matched) / len(required)) if required else 0

    tips = ["Note: the AI service was unavailable, so this is a basic keyword "
            "match, not a full AI analysis." + (f" ({reason})" if reason else "")]
    if not required:
        tips.append("No known skills were found. Paste the full job description and try again.")
    elif missing:
        tips.append("Consider adding or learning: " + ", ".join(missing[:5]) + ".")
    else:
        tips.append("Your resume covers the key skills found in this job description.")
    tips.append("Click Analyze again in a minute to get the full AI analysis.")

    return {
        "required_skills": required,
        "matched_skills": matched,
        "missing_skills": missing,
        "match_score": score,
        "tips": tips,
    }


def _call(api_key, model, prompt):
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=TIMEOUT_MS),
    )
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    text = response.text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(text)


def analyze_job(job_description, resume_text):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")

    prompt = PROMPT.format(job=job_description, resume=resume_text)
    models = [os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")]
    fallback = os.getenv("GEMINI_FALLBACK_MODEL")
    if fallback:
        models.append(fallback)

    last_error = ""
    for model in models:
        try:
            return _call(api_key, model, prompt)
        except Exception as exc:
            last_error = str(exc)[:90]

    return basic_analysis(job_description, resume_text, last_error)