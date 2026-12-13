
# AEM-Style Modular Content & Static Site Generator

A beginner-friendly mini project inspired by Adobe Experience Manager (AEM).

## What it does
- Stores website content separately in `content/site_content.json`.
- Builds pages from reusable Python components (header, hero, cards, footer).
- Uses one HTML page template and one CSS file.
- Generates a ready-to-host static website in the `output/` folder.

## Requirements
- Python 3.8 or newer
- No external Python packages

## Run it
Open a terminal in this project folder and run:

```bash
python generate_site.py
```

Then open `output/index.html` in your browser.

## Change the website content
Edit `content/site_content.json` and run the generator again.
You can change the title, hero text, navigation links, cards and footer without editing the Python layout code.

## Project flow
`site_content.json` -> `generate_site.py` -> reusable components -> `templates/page.html` + CSS -> `output/index.html`

## AEM connection (important interview point)
This is an educational AEM-inspired model, not Adobe Experience Manager itself:
- Content JSON = content authored in a CMS
- Python component functions = reusable components
- `page.html` = page template
- `generate_site.py` = publishing/build process
- `output/` = published static website

Real AEM has a content repository, authoring interface, permissions, workflows, Sling, JCR and many more capabilities. This project demonstrates the basic content/component/template/publishing idea.
