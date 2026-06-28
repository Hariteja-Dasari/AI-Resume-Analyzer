def match_job_description(resume_skills, jd_text):

    jd_skills = []

    skills_db = [

        "Python",
        "Java",
        "C++",
        "React",
        "Node.js",
        "SQL",
        "MySQL",
        "MongoDB",
        "Machine Learning",
        "FastAPI",
        "AWS",
        "Docker",
        "Git"

    ]

    for skill in skills_db:

        if skill.lower() in jd_text.lower():

            jd_skills.append(skill)

    matched = []

    missing = []

    for skill in jd_skills:

        if skill in resume_skills:

            matched.append(skill)

        else:

            missing.append(skill)

    if len(jd_skills) > 0:

        match_percentage = int(

            (len(matched) / len(jd_skills)) * 100

        )

    else:

        match_percentage = 0

    return {

        "matched": matched,

        "missing": missing,

        "match_percentage": match_percentage

    }