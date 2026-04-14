from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2

app = Flask(__name__)
CORS(app)

# Skill keywords
SKILLS_DB = ["python", "ai", "machine learning", "data science", "design", "business"]

def detect_skills(text):
    found = []
    for skill in SKILLS_DB:
        if skill in text:
            found.append(skill)
    return found

def career_logic(text):
    careers = []

    if "python" in text or "ai" in text:
        careers.append(("Data Scientist", 90))
        careers.append(("AI Engineer", 85))

    if "design" in text:
        careers.append(("UI/UX Designer", 80))

    if "business" in text:
        careers.append(("Business Analyst", 75))

    if not careers:
        careers.append(("General Career Path", 50))

    return careers


@app.route('/career', methods=['POST'])
def career():
    data = request.json
    text = (data.get('skills', '') + " " + data.get('interests', '')).lower()

    skills = detect_skills(text)
    careers = career_logic(text)

    return jsonify({
        "skills": skills,
        "careers": [{"title": c[0], "match": c[1]} for c in careers]
    })


@app.route('/upload', methods=['POST'])
def upload_resume():
    file = request.files['resume']
    text = ""

    if file and file.filename.endswith('.pdf'):
        pdf = PyPDF2.PdfReader(file)
        for page in pdf.pages:
            text += page.extract_text()

    text = text.lower()

    skills = detect_skills(text)
    careers = career_logic(text)

    return jsonify({
        "skills": skills,
        "careers": [{"title": c[0], "match": c[1]} for c in careers]
    })


if __name__ == '__main__':
    app.run(debug=True)