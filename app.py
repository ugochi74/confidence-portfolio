from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "name": "Personal Blog",
        "category": "Flask · Content Management",
        "description": "A personal publishing platform with article pages and an admin area for creating, editing, and managing posts.",
        "status": "In development",
        "link": "https://github.com/ugochi74/personal-blog",
        "featured": True,
    },
    {
        "name": "Jewelry Store",
        "category": "Web Development",
        "description": "A web project focused on presenting a jewelry business online with a clear, customer-friendly experience.",
        "status": "Project repository",
        "link": "https://github.com/ugochi74/jewerystore",
        "featured": False,
    },
    {
        "name": "Word Matching",
        "category": "Python · Flask",
        "description": "An interactive word-matching game built around randomized rounds and a limited-hint gameplay experience.",
        "status": "Project repository",
        "link": "https://github.com/ugochi74/word-matching",
        "featured": False,
    },
    {
        "name": "Expense Tracker REST API",
        "category": "Python · Flask · REST API",
        "description": "A personal expense management API for recording and managing transactions, reviewing expense totals, filtering and sorting records, and converting amounts between currencies.",
        "status": "Project repository",
        "link": "https://github.com/ugochi74/expense-tracker",
        "featured": True,
    },
    {
        "name": "The AI Forge",
        "category": "AI Engineering · Learning",
        "description": "A structured, hands-on learning repository documenting mathematics foundations and the building blocks of AI engineering.",
        "status": "Learning in progress",
        "link": "https://github.com/ugochi74/The-AI-Forge",
        "featured": True,
    },
    {
        "name": "CampusFlow",
        "category": "Python · Application Development",
        "description": "An application project involving validation, search functionality, and practical software development workflows.",
        "status": "In progress",
        "link": None,
        "featured": False,
    },
]

SKILLS = [
    ("Python", "Programming"),
    ("Flask", "Backend web development"),
    ("HTML & CSS", "Web fundamentals"),
    ("JavaScript", "Frontend fundamentals"),
    ("Git & GitHub", "Version control"),
    ("Linear Algebra", "AI foundations"),
    ("Machine Learning", "Learning focus"),
    ("Generative AI", "Learning focus"),
    ("Neural Networks", "AI foundations"),
    ("Problem Solving", "Engineering practice"),
]

TIMELINE = [
    {
        "label": "Programming foundations",
        "detail": "Building confidence with Python, functions, loops, conditionals, and writing small programs.",
        "state": "Foundation",
    },
    {
        "label": "Web application development",
        "detail": "Creating Flask applications and learning how routes, templates, authentication, and static assets work together.",
        "state": "Building",
    },
    {
        "label": "Git and project workflow",
        "detail": "Practising repository management, commits, documentation, and maintaining projects on GitHub.",
        "state": "Practising",
    },
    {
        "label": "Mathematics for AI",
        "detail": "Studying vectors, matrices, dot products, cosine similarity, linear layers, ReLU, and vector spaces.",
        "state": "Learning",
    },
    {
        "label": "AI engineering",
        "detail": "Working toward deeper understanding of machine learning, neural networks, Generative AI, and intelligent systems.",
        "state": "Ongoing",
    },
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        projects=PROJECTS,
        skills=SKILLS,
        timeline=TIMELINE,
    )

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
