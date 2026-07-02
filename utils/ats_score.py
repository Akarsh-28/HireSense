def calculate_ats_score(text):

    score = 50

    text = text.lower()

    keywords = [
        "project",
        "skills",
        "experience",
        "leadership",
        "achievement"
    ]

    for keyword in keywords:
        if keyword in text:
            score += 10

    return min(score, 100)