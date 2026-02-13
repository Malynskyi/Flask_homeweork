from flask import Flask, render_template

app = Flask(__name__)

subjects = [
    "Programming",
    "Math",
    "English",
    "databases"
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/subjects")
def show_subjects():
    return render_template("subjects.html", subjects=subjects)

@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
