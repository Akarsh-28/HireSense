import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def review_resume(resume_text):

    prompt = f"""
You are an experienced recruiter.

Review this resume.

Provide:

1. Overall Score (/100)
2. Strengths
3. Weaknesses
4. Missing Skills
5. Suggestions

Resume:

{resume_text}
"""

    response = model.generate_content(prompt)

    return response.text