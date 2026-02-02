def analyze_resume(resume: str, job: str) -> dict:
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    match_score = len(resume_words & job_words) / max(len(job_words), 1) * 100

    return {
        "match_score": round(match_score, 2),
        "missing_keywords": list(job_words - resume_words)
    }
