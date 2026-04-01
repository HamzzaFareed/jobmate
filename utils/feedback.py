def suggest_improvements(resume_skills, job_skills):
    # Join skill lists into strings (if needed)
    if isinstance(resume_skills, list):
        resume_text = ' '.join(resume_skills)
    else:
        resume_text = resume_skills

    if isinstance(job_skills, list):
        job_text = ' '.join(job_skills)
    else:
        job_text = job_skills

    # Now you can safely use .lower()
    resume_words = set(resume_text.lower().split())
    job_words = set(job_text.lower().split())

    missing_skills = job_words - resume_words

    suggestions = [f"Consider adding '{skill}' to your resume." for skill in missing_skills]
    return suggestions
