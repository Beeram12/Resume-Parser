from pydantic import BaseModel
from typing import List, Optional

# For Education details
class Education(BaseModel):
    degree: Optional[str]
    institution: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    cgpa: Optional[str]

# For Experience details
class Experience(BaseModel):
    role: Optional[str]
    company: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    description: Optional[str]

# For coding profiles
class CodingLinks(BaseModel):
    github: Optional[str]
    leetcode: Optional[str]
    codeforces: Optional[str]
    hackerrank: Optional[str]

# For projects
class Project(BaseModel):
    name: Optional[str]
    description: Optional[str]
    technologies: Optional[List[str]]
    link: Optional[str]

# For the overall resume data
class ResumeData(BaseModel):
    name: str
    email: Optional[str]
    phone: Optional[str]
    skills: List[str]
    education: List[Education]
    experience: List[Experience]
    summary: Optional[str]
    coding_links: Optional[CodingLinks]
    projects: Optional[List[Project]]