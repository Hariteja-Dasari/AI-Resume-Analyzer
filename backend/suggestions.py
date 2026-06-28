def generate_suggestions(ats, missing_skills):

    suggestions = []

    if ats < 80:

        suggestions.append(
            "Improve resume formatting and add more project details."
        )

    for skill in missing_skills:

        suggestions.append(
            f"Consider adding experience or projects using {skill}."
        )

    if len(suggestions) == 0:

        suggestions.append(
            "Excellent resume. Keep updating your projects regularly."
        )

    return suggestions