from flask import Flask, render_template, request, make_response
import pdfkit

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        skills = request.form["skills"]
        html = render_template("resume.html", name=name, email=email, skills=skills)
        response = make_response(html)
        return response
    return render_template("form.html")

app.run(debug=True)
