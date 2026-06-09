from pydantic import BaseModel
from typing import List, Optional

class Education(BaseModel):
    degree: Optional[str]
    institution: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    cgpa: Optional[str]

class Experience(BaseModel):
    role: Optional[str]
    company: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    description: Optional[str]

class ResumeData(BaseModel):
    name: str
    email: Optional[str]
    phone: Optional[str]
    skills: List[str]
    education: List[Education]
    experience: List[Experience]
    summary: Optional[str]