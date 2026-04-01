import spacy
import fitz  
import os
import re

nlp = spacy.load("en_core_web_sm")

SKILL_DB = {
    'python', 'java', 'c++', 'sql', 'javascript', 'html', 'css',
    'machine learning', 'deep learning', 'nlp', 'git', 'docker',
    'flask', 'django', 'pandas', 'numpy', 'tensorflow', 'pytorch',
    'communication', 'leadership', 'problem-solving', 'teamwork'
}

def read_file(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.txt':
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    elif ext == '.pdf':
        text = ""
        doc = fitz.open(path)
        for page in doc:
            text += page.get_text()
        return text
    else:
        raise ValueError("Unsupported file type: " + ext)

def extract_name_email(text):
    doc = nlp(text)

    name = None
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text.strip()
            break

    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_match = re.search(email_pattern, text)
    email = email_match.group() if email_match else None

    return name, email

def extract_skills(text):
    doc = nlp(text.lower())
    found_skills = set()

    for ent in doc.ents:
        if ent.label_ in ['ORG', 'PRODUCT', 'WORK_OF_ART', 'PERSON']:
            if ent.text.strip().lower() in SKILL_DB:
                found_skills.add(ent.text.strip().lower())

    for token in doc:
        if token.text.lower() in SKILL_DB:
            found_skills.add(token.text.lower())

    for skill in SKILL_DB:
        if skill in text.lower():
            found_skills.add(skill)

    return sorted(list(found_skills))[:3]  
