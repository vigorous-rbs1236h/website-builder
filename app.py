
from flask import Flask, render_template, request , send_from_directory
from generate import generate_website
import json
import os

app = Flask(__name__)

# Project folders
CONTENT_FOLDER = "content"
OUTPUT_FOLDER = "output"

# Create output folder if it does not exist
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("dashboard.html")


@app.route("/generate", methods=["POST"])
def generate():

    company = request.form["company"]
    heading = request.form["heading"]
    description = request.form["description"]
    email = request.form["email"]
    phone = request.form["phone"]
    linkedin = request.form["linkedin"]
    github = request.form["github"]

    services_text = request.form["services"]

    services = []

    for line in services_text.splitlines():

        if "|" in line:

            title, details = line.split("|", 1)

            services.append({
                "title": title.strip(),
                "description": details.strip()
            })

    website_data = {
        "company": company,
        "heading": heading,
        "description": description,
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "github": github,
        "services": services
    }

    os.makedirs(CONTENT_FOLDER, exist_ok=True)

    # Save information in JSON
    with open(
        os.path.join(CONTENT_FOLDER, "site_content.json"),
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(website_data, file, indent=4)

    # Call our Python website generator
    generate_website()

    return render_template(
        "dashboard.html",
        message="Website generated successfully!",
        preview=True
    )
@app.route("/preview")
def preview():

    return send_from_directory(
        OUTPUT_FOLDER,
        "index.html"
    )


if __name__ == "__main__":
    app.run(debug=True)
