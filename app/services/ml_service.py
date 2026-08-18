from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re
from app.services.llm_service import generate_interview_questions

# Load model lazily
model = None

def get_model():
    global model
    if model is None:
        model = SentenceTransformer("all-MiniLM-L6-v2")
    return model

# Basic list of skills for extraction heuristics
COMMON_SKILLS = [
    "python", "java", "c++", "javascript", "react", "node.js", "sql", "postgresql",
    "machine learning", "deep learning", "nlp", "fastapi", "docker", "kubernetes",
    "aws", "gcp", "azure", "git", "ci/cd", "agile", "scrum", "data analysis",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "html", "css", "vue"
]

def extract_skills(text: str) -> list[str]:
    text_lower = text.lower()
    found_skills = []
    for skill in COMMON_SKILLS:
        # Check for whole word match
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found_skills.append(skill)
    return found_skills

def analyze_resume_against_jd(resume_text: str, job_description: str) -> dict:
    embedder = get_model()
    
    # Calculate Similarity
    embeddings = embedder.encode([resume_text, job_description])
    similarity_score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    match_percentage = round(float(similarity_score) * 100, 2)
    
    # Ensure it's between 0 and 100
    match_percentage = max(0.0, min(100.0, match_percentage))

    # Extract Skills
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))
    
    matched_skills = list(resume_skills.intersection(jd_skills))
    missing_skills = list(jd_skills.difference(resume_skills))
    
    # Generate Summary heuristically
    word_count = len(resume_text.split())
    resume_summary = f"The candidate's resume contains approximately {word_count} words. "
    if match_percentage > 75:
        resume_summary += "It shows a strong alignment with the job description, highlighting key technical competencies."
    elif match_percentage > 50:
        resume_summary += "It shows a moderate alignment with the job description. Some key requirements are met, but there are areas for improvement."
    else:
        resume_summary += "It shows a weak alignment with the job description. The candidate may lack core skills required for this role."

    # Generate Recommendations
    recommendations = []
    if missing_skills:
        recommendations.append(f"Consider acquiring or highlighting the following skills: {', '.join(missing_skills[:5])}.")
    if match_percentage < 60:
        recommendations.append("Tailor the resume more closely to the job description by using similar keywords and terminology.")
    if len(resume_skills) < 3:
        recommendations.append("Ensure that technical skills are clearly listed in a dedicated 'Skills' section.")
    if not recommendations:
        recommendations.append("The resume looks solid! Keep highlighting your impact and achievements.")

    # Generate Interview Questions using LLM
    interview_questions = generate_interview_questions(resume_text, job_description, 100)
        
    return {
        "match_percentage": match_percentage,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_summary": resume_summary,
        "recommendations": recommendations,
        "interview_questions": interview_questions
    }
