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
    "Deep Learning",
    "FastAPI",
    "Django",
    "AWS",
    "Docker",
    "Git"

]


def extract_skills(text):

    found = []

    for skill in skills_db:

        if skill.lower() in text.lower():

            found.append(skill)

    return found