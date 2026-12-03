# Confidence Ugochukwu — Portfolio

A responsive personal portfolio built with Flask, HTML, CSS, and JavaScript.

## Features

- Dark, modern responsive design
- About, skills, projects, learning journey, and contact sections
- Project links to GitHub repositories
- Mobile navigation and subtle scroll-reveal effects
- Flask-powered page rendering
- Render deployment configuration included

## Run locally

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the development server:

   ```bash
   python app.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

## Deploy for free with Render

1. Push this project to a GitHub repository.
2. Sign in to [Render](https://render.com/) and connect your GitHub account.
3. Choose **New + → Blueprint** and select this repository.
4. Render will read `render.yaml` and configure the web service.
5. Deploy and open the generated `onrender.com` URL.

The free web service may spin down after inactivity, so the first request after a quiet period can take longer.

## Personalise before publishing

- Review every project description and status in `app.py`.
- Add or update repository links only when the project is public.
- Add a professional headshot if you want one; the current design intentionally uses a code-inspired visual instead of a placeholder portrait.
- Add a professional contact email once you choose which address should be public.
- Update the About section to reflect your current experience accurately.

## Tech stack

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Gunicorn
- Render
