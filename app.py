from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Text
import os

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

app = Flask(__name__, static_folder="static")
CORS(app)

if not os.path.exists('instance'):
    os.makedirs('instance')

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instance", "meapi.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

class Profile(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(120))
    phone: Mapped[str] = mapped_column(String(20), default="")
    location: Mapped[str] = mapped_column(String(100), default="")
    linkedin: Mapped[str] = mapped_column(String(200), default="")
    profile_image: Mapped[str] = mapped_column(String(200), default="")
    summary: Mapped[str] = mapped_column(Text, default="")

class Skill(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    level: Mapped[int] = mapped_column()

class Project(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    tools_used: Mapped[str] = mapped_column(String(300))
    skill: Mapped[str] = mapped_column(String(120))

class Experience(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    company: Mapped[str] = mapped_column(String(200))
    duration: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)

class Education(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    degree: Mapped[str] = mapped_column(String(200))
    institution: Mapped[str] = mapped_column(String(300))
    year: Mapped[str] = mapped_column(String(50))
    score: Mapped[str] = mapped_column(String(100))

class Achievement(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    issuer: Mapped[str] = mapped_column(String(200))

@app.route("/", methods=["GET"])
def root():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/skills", methods=["GET"])
def skills_page():
    return send_from_directory(app.static_folder, "skills.html")

@app.route("/projects", methods=["GET"])
def projects_page():
    return send_from_directory(app.static_folder, "projects.html")

@app.route("/experience", methods=["GET"])
def experience_page():
    return send_from_directory(app.static_folder, "experience.html")

@app.route("/download_resume")
def download_resume():
    try:
        return send_from_directory(os.path.join(app.static_folder, 'files'), 'Sarthak_Rekhi.pdf', as_attachment=True)
    except FileNotFoundError:
        return jsonify({"error": "Resume file not found"}), 404

@app.route("/profile", methods=["GET"])
def get_profile():
    p = Profile.query.first()
    if not p:
        return jsonify({}), 200
    return jsonify({
        "id": p.id,
        "name": p.name,
        "email": p.email,
        "phone": p.phone,
        "location": p.location,
        "linkedin": p.linkedin,
        "profile_image": p.profile_image,
        "summary": p.summary
    }), 200

@app.route("/api/skills", methods=["GET"])
def get_skills():
    skills = Skill.query.all()
    return jsonify([{"name": s.name, "level": s.level} for s in skills])

@app.route("/api/projects", methods=["GET"])
def get_projects():
    projects = Project.query.all()
    return jsonify([{"title": p.title, "description": p.description, "skill": p.skill} for p in projects])

@app.route("/api/experience", methods=["GET"])
def get_experience():
    experiences = Experience.query.all()
    return jsonify([{"title": e.title, "company": e.company, "duration": e.duration, "description": e.description} for e in experiences])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
