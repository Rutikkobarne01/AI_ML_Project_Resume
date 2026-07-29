import re

# =====================================================
# Extract Candidate Name
# =====================================================

def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line.split()) >= 2 and len(line) < 40:

            return line

    return "Not Found"


# =====================================================
# Extract Email
# =====================================================

def extract_email(text):

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if email:
        return email[0]

    return "Not Found"


# =====================================================
# Extract Phone
# =====================================================

def extract_phone(text):

    phone = re.findall(
        r"(?:\+91[- ]?)?[6-9]\d{9}",
        text
    )

    if phone:
        return phone[0]

    return "Not Found"


# =====================================================
# Skill Database
# =====================================================

SKILLS_DATABASE = [

    "Java",
    "Python",
    "SQL",
    "MySQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "ReactJS",
    "Spring",
    "Spring Boot",
    "Hibernate",
    "Servlet",
    "JSP",
    "JDBC",
    "Flask",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "Keras",
    "Pandas",
    "NumPy",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Power BI",
    "Excel",
    "C",
    "C++",
    "OOP"

]


# =====================================================
# Extract Skills
# =====================================================

def extract_skills(text):

    resume = text.lower()

    found = []

    for skill in SKILLS_DATABASE:

        if skill.lower() in resume:

            found.append(skill)

    if found:

        return ", ".join(sorted(set(found)))

    return "Not Found"


# =====================================================
# Predict Job Role
# =====================================================

def predict_role(skills):

    skills = skills.lower()

    if "spring boot" in skills and "react" in skills:
        return "Java Full Stack Developer"

    elif "spring boot" in skills:
        return "Backend Java Developer"

    elif "java" in skills:
        return "Java Developer"

    elif "python" in skills and "machine learning" in skills:
        return "Machine Learning Engineer"

    elif "python" in skills:
        return "Python Developer"

    elif "react" in skills:
        return "Frontend Developer"

    elif "sql" in skills:
        return "Database Developer"

    else:
        return "Software Engineer"


# =====================================================
# ATS Score
# =====================================================

def calculate_ats_score(skills):

    if skills == "Not Found":
        return 0

    found = len(skills.split(","))

    total = len(SKILLS_DATABASE)

    score = int((found / total) * 100)

    if score > 100:
        score = 100

    return score


# =====================================================
# Missing Skills
# =====================================================

def missing_skills(skills):

    if skills == "Not Found":

        return SKILLS_DATABASE

    found = [s.strip().lower() for s in skills.split(",")]

    missing = []

    for skill in SKILLS_DATABASE:

        if skill.lower() not in found:

            missing.append(skill)

    return missing


# =====================================================
# Resume Strength
# =====================================================

def strengths(skills):

    if skills == "Not Found":

        return ["No Technical Skills Found"]

    return [s.strip() for s in skills.split(",")]


# =====================================================
# AI Recommendation
# =====================================================

def recommendation(skills):

    miss = missing_skills(skills)

    if len(miss) == 0:

        return "Excellent Resume. Suitable for most software development roles."

    return (
        "To improve your ATS score, learn: "
        + ", ".join(miss[:5])
    )