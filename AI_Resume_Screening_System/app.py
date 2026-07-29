from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    send_from_directory
)

import os
from werkzeug.utils import secure_filename

from utils.pdf_parser import extract_pdf_text
from utils.doc_parser import extract_doc_text
from utils.extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_skills,
    predict_role,
    calculate_ats_score,
    strengths,
    missing_skills,
    recommendation
)

from database.database import (
    create_table,
    insert_candidate,
    get_all_candidates,
    total_candidates,
    average_score,
    shortlisted,
    rejected
)

app = Flask(__name__)

# ===================================================
# Secret Key
# ===================================================
app.secret_key = "resume_screening_secret_key"

# ===================================================
# Database
# ===================================================
create_table()

# ===================================================
# Upload Folder
# ===================================================
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===================================================
# LOGIN
# ===================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "").strip()

        print("Entered Email:", email)
        print("Entered Password:", password)

        if email == "admin@gmail.com" and password == "admin123":

            session["admin"] = True
            return redirect("/dashboard")

        return render_template(
            "login.html",
            error="Invalid Email or Password"
        )

    return render_template("login.html")


# ===================================================
# LOGOUT
# ===================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


# ===================================================
# HOME
# ===================================================

@app.route("/")
def home():

    return render_template("index.html")


# ===================================================
# UPLOAD RESUME
# ===================================================

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        if "resume" not in request.files:
            return "Please Select Resume"

        file = request.files["resume"]

        if file.filename == "":
            return "Please Select Resume"

        filename = secure_filename(file.filename)

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        file.save(filepath)

        # Read Resume
        if filename.lower().endswith(".pdf"):

            text = extract_pdf_text(filepath)

        elif filename.lower().endswith(".docx"):

            text = extract_doc_text(filepath)

        else:

            return "Only PDF and DOCX files are allowed."

        # Extract Candidate Details
        name = extract_name(text)

        email = extract_email(text)

        phone = extract_phone(text)

        skills = extract_skills(text)

        role = predict_role(skills)

        score = calculate_ats_score(skills)

        resume_strengths = strengths(skills)

        resume_missing = missing_skills(skills)

        ai_recommendation = recommendation(skills)

        # Save Candidate
        insert_candidate(
            name,
            email,
            phone,
            skills,
            role,
            score,
            filename
        )

        # Show Result
        return render_template(
            "result.html",
            filename=filename,
            name=name,
            email=email,
            phone=phone,
            skills=skills,
            role=role,
            score=score,
            resume_text=text,
            strengths=resume_strengths,
            missing=resume_missing,
            recommendation=ai_recommendation
        )

    return render_template("upload.html")

# ===================================================
# DASHBOARD
# ===================================================

@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect("/login")

    candidates = get_all_candidates()

    total = total_candidates()

    avg = average_score()

    selected = shortlisted()

    rejected_count = rejected()

    return render_template(
        "dashboard.html",
        candidates=candidates,
        total=total,
        average=avg,
        shortlisted=selected,
        rejected=rejected_count
    )


# ===================================================
# VIEW RESUME
# ===================================================

@app.route("/resume/<filename>")
def view_resume(filename):

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )


# ===================================================
# DOWNLOAD RESUME
# ===================================================

@app.route("/download/<filename>")
def download_resume(filename):

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )


# ===================================================
# RUN APP
# ===================================================

if __name__ == "__main__":
    app.run(debug=True)