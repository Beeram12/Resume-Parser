import os
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.schema import ResumeData

def parse_resume(resume_text:str) -> ResumeData:
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.2)
    
    structured_llm = llm.with_structured_output(ResumeData)
    prompt = f"""
    Extract the following information from the resume text:
    1. Name
    2. Email
    3. Phone number
    4. Skills (list)
    5. Education (list of degree, institution, start date, end date, cgpa)
    6. Experience (list of role, company, start date, end date, description)
    7. Summary
    8. Coding links (github, leetcode, codeforces, hackerrank)
    9. Projects (list of name, description, technologies used, link)

    Resume Text:
    {resume_text}
    """

    response = structured_llm.invoke(prompt)
    
    # Assuming the response is a JSON string that can be directly parsed into ResumeData
    return response