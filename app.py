from flask import Flask , render_template , url_for, request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Auto ID
    student_id = db.Column(db.String(20), nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    enroll_date = db.Column(db.String(20), nullable=False)
    added = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Student {self.name}>"

 
@app.route("/")
def index():
    students = Student.query.all()
    return render_template("index.html", students=students)
    
@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        new_student = Student(
            student_id=request.form["student_id"],
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            department=request.form["department"],
            enroll_date=request.form["enroll_date"]
        )
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for("index"))

    return render_template("add_student.html")

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    student = Student.query.get_or_404(id)

    if request.method == "POST":
        student.student_id = request.form["student_id"]
        student.name = request.form["name"]
        student.email = request.form["email"]
        student.phone = request.form["phone"]
        student.department = request.form["department"]
        student.enroll_date = request.form["enroll_date"]

        db.session.commit()
        return redirect(url_for("index"))

    return render_template("update_student.html", student=student)

@app.route("/delete/<int:id>")
def delete(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("index"))

@app.cli.command("init-db")
def init_db():
    """Initialize the database (create tables)."""
    db.create_all()
    print(" Database initialized!")

if __name__ == "__main__":
    app.run(debug=True)