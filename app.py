from flask import Flask, render_template, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///team.db'
db = SQLAlchemy(app)

class TeamMember(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    available = db.Column(db.Boolean, default=True)

with app.app_context():
    db.create_all()

    if TeamMember.query.count() == 0:
        members = [
            TeamMember(name="Rahul", available=True),
            TeamMember(name="Priya", available=False),
            TeamMember(name="Anjali", available=True)
        ]
        db.session.add_all(members)
        db.session.commit()

@app.route("/")
def home():
    members = TeamMember.query.all()
    return render_template("index.html", members=members)

@app.route("/toggle/<int:id>")
def toggle(id):
    member = TeamMember.query.get(id)
    member.available = not member.available
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

