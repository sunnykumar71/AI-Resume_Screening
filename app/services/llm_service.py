import os
from google import genai
from google.genai import types
import json
from dotenv import load_dotenv

load_dotenv()

def get_client():
    try:
        return genai.Client()
    except Exception as e:
        print(f"Failed to initialize Gemini Client: {e}")
        return None

def generate_interview_questions(resume_text: str, jd_text: str, count: int = 100) -> list[str]:
    client = get_client()
    if not client:
        return [f"Fallback question {i}: Can you explain a complex project you worked on?" for i in range(1, count+1)]
        
    prompt = f"""
    You are an expert technical interviewer.
    Given the following candidate's resume and the job description, generate EXACTLY {count} distinct and relevant interview questions.
    The questions should range from basic to advanced, covering both technical and behavioral aspects related to the job.
    Return ONLY a raw valid JSON array of strings, where each string is an interview question. Do not include any other text or markdown formatting.

    RESUME:
    {resume_text[:2000]}...
    
    JOB DESCRIPTION:
    {jd_text[:1000]}...
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=prompt,
        )
        
        # Clean up the response text to extract the JSON array
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.startswith("```"):
            text = text[3:]
        if text.endswith("```"):
            text = text[:-3]
        text = text.strip()
        
        import json
        questions = json.loads(text)
        
        # Ensure it's a list and has enough questions
        if not isinstance(questions, list):
            questions = [str(q) for q in questions.values()] if isinstance(questions, dict) else [str(questions)]
            
        return questions
    except Exception as e:
        print(f"LLM generation failed: {e}")
        # fallback if API fails or no key
        return [f"Fallback question {i}: Can you explain a complex project you worked on?" for i in range(1, count+1)]

def chat_with_candidate(question: str, user_answer: str) -> str:
    client = get_client()
    if not client:
        return "I'm having trouble connecting to my brain right now, but your answer is noted!"
        
    prompt = f"""
    You are an expert interviewer. The candidate was asked the following question:
    "{question}"
    
    The candidate provided the following answer:
    "{user_answer}"
    
    Provide constructive feedback, evaluate their answer, and if they are wrong or missed something, politely provide the correct information. Keep your response conversational and under 150 words.
    """
    try:
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return "I'm having trouble connecting to my brain right now, but your answer is noted!"
