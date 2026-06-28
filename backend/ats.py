keywords = [

    "Python",
    "Projects",
    "Internship",
    "SQL",
    "React",
    "Machine Learning",
    "Git"

]

def calculate_ats(text):

    score = 0

    for keyword in keywords:

        if keyword.lower() in text.lower():

            score += 15

    return min(score,100)