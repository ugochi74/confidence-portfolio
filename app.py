from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "name": "Personal Blog",
        "category": "Flask · Content Management",
        "description": "A website where visitors can read published articles, explore ideas, and keep up with new posts.",
        "details": "A personal publishing website where visitors can read articles and explore ideas. It also includes a private admin area for managing the content that appears on the site."",
        "status": "Live website",
        "link": "https://github.com/ugochi74/personal-blog",
        "live_link": "https://personal-blog-wxjr.onrender.com",
        "featured": True,
    },
    {
        "name": "Jewelry Store",
        "category": "Web Development",
        "description": "A website project designed to help a jewelry business present its products and information to customers.",
        "details": "A website project focused on presenting a jewelry business online. The goal is to give visitors a clear, customer-friendly way to explore the business and its jewelry offering."",
        "status": "Project repository",
        "link": "https://github.com/ugochi74/jewerystore",
        "live_link": None,
        "featured": False,
    },
    {
        "name": "Word Matching",
        "category": "Python · Flask · JavaScript",
        "description": "A learning game that helps players practise vocabulary by matching words with their meanings.",
        "details": "An educational word game where players practise vocabulary through themed questions. It includes different difficulty levels, timed rounds, random questions, and streak tracking to make learning more engaging."",
        "status": "Live website",
        "link": "https://github.com/ugochi74/word-matching",
        "live_link": "https://word-matching-u110.onrender.com",
        "featured": False,
    },
    {
        "name": "Expense Tracker REST API",
        "category": "Python · Flask · REST API",
        "description": "A tool for recording spending, reviewing expense totals, organising transactions, and converting amounts between currencies.",
        "details": "A personal finance project that helps organise expense information. It supports recording transactions, checking totals, finding and sorting records, and converting amounts between currencies."",
        "status": "Live website",
        "link": "https://github.com/ugochi74/expense-tracker",
        "live_link": "https://expense-tracker-3-r2ta.onrender.com/",
        "featured": True,
    },
    {
        "name": "The AI Forge",
        "category": "AI Engineering · Learning",
        "description": "A learning repository that documents practical study of mathematics and the foundations behind artificial intelligence.",
        "details": "A learning project that records a step-by-step journey through the mathematics and core ideas used in artificial intelligence. It includes practical code and notes from the topics being studied."",
        "status": "Learning in progress",
        "link": "https://github.com/ugochi74/The-AI-Forge",
        "live_link": None,
        "featured": True,
    },
    {
        "name": "CampusFlow",
        "category": "Python · Application Development",
        "description": "An application project exploring ways to make campus-related information and tasks easier to organise.",
        "details": "A software project focused on campus-related workflows. Its development work includes input validation and search features, with the aim of making information and tasks easier to work with."",
        "status": "In progress",
        "link": None,
        "live_link": None,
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
