
import json
import os

from flask import render_template


# Project folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CONTENT_FILE = os.path.join(
    BASE_DIR, "content", "site_content.json"
)

OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")


def generate_website():

    # Read website information from JSON
    with open(CONTENT_FILE, "r", encoding="utf-8") as file:
        website_data = json.load(file)

    # Create output folder if it does not exist
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Generate HTML using our template
    html = render_template(
        "generated_sites.html",
        data=website_data
    )

    # Save generated website
    output_path = os.path.join(
        OUTPUT_FOLDER, "index.html"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(html)

    return output_path
