from flask import Flask, render_template, request
import os
from utils.parser import read_file, extract_skills, extract_name_email
from utils.matcher import get_match_score
from utils.feedback import suggest_improvements

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def match():
    if request.method == "POST":
    
        resume_file = request.files["resume"]
        resume_path = os.path.join("data/resumes", resume_file.filename)
        resume_file.save(resume_path)

        resume_text = read_file(resume_path)
        name, email = extract_name_email(resume_text)
        resume_skills = extract_skills(resume_text)

        job_text = request.form["job_description"]
        job_skills = extract_skills(job_text)

        score = get_match_score(resume_text, job_text)
        suggestions = suggest_improvements(resume_skills, job_skills)

        matched_skills = list(set(resume_skills).intersection(set(job_skills)))

        return render_template("index.html",
                               score=score,
                               suggestions=suggestions,
                               name=name,
                               email=email,
                               resume_skills=resume_skills,
                               matched_skills=matched_skills)

    # For GET requests, just render the form
    return render_template("index.html", score=None)

if __name__ == "__main__":
    app.run(debug=True)
