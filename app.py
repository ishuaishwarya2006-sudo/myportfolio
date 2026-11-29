
from flask import Flask, render_template, request, send_from_directory, redirect
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
RESUME_FOLDER = BASE_DIR / "resume"
CERTIFICATE_FOLDER = BASE_DIR / "static" / "certificates"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/resume")
def resume():
    file_path = RESUME_FOLDER / "resume.pdf"

    if file_path.exists():
        return send_from_directory(RESUME_FOLDER, "resume.pdf")

    return "Resume not uploaded yet. Please add resume.pdf to the resume folder."


@app.route("/download-resume")
def download_resume():
    file_path = RESUME_FOLDER / "resume.pdf"

    if file_path.exists():
        return send_from_directory(
            RESUME_FOLDER, "resume.pdf", as_attachment=True
        )

    return "Resume not uploaded yet. Please add resume.pdf to the resume folder."


@app.route("/certificate/<filename>")
def certificate(filename):
    return send_from_directory(CERTIFICATE_FOLDER, filename)


@app.route("/contact", methods=["POST"])
def contact():
    details = request.form.to_dict()

    with open(BASE_DIR / "contact_messages.txt", "a", encoding="utf-8") as file:
        file.write(str(details) + "\n")

    return redirect("/#contact")


if __name__ == "__main__":
    app.run(debug=True)

