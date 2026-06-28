from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from resume_parser import extract_text
from skills import extract_skills
from ats import calculate_ats
from matcher import match_job_description
from suggestions import generate_suggestions


app = FastAPI()


# Enable CORS

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)


# Home Route

@app.get("/")
def home():

    return {

        "message": "AI Resume Analyzer Running"

    }


# Analyze Resume Route

@app.post("/analyze")
async def analyze_resume(

    file: UploadFile = File(...),

    job_description: str = Form(...)

):

    # Extract text from uploaded PDF

    text = extract_text(file.file)


    # Extract skills

    skills = extract_skills(text)


    # Calculate ATS score

    ats = calculate_ats(text)


    # Match resume skills with Job Description

    match_result = match_job_description(

        skills,

        job_description

    )


    # Generate AI suggestions

    suggestions = generate_suggestions(

        ats,

        match_result["missing"]

    )


    # Return response

    return {

        "ATS Score": ats,

        "Skills Found": skills,

        "Matched Skills": match_result["matched"],

        "Missing Skills": match_result["missing"],

        "Match Percentage": str(match_result["match_percentage"]) + "%",

        "Suggestions": suggestions

    }