# vuln/app.py
from flask import Flask, request, redirect, render_template

app = Flask(__name__)
posts = []  # in-memory "DB"

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", posts=posts)

@app.route("/post", methods=["POST"])
def post():
    text = request.form.get("text", "")
    posts.append(text)  # store raw (vulnerable)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
