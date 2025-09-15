# fixed/app.py
from flask import Flask, request, redirect, render_template
import markupsafe
import bleach

app = Flask(__name__)
posts = []  # in-memory "DB"

# Allowed HTML (example) if you want minimal formatting:
ALLOWED_TAGS = ['b', 'i', 'em', 'strong', 'a']
ALLOWED_ATTRS = {'a': ['href', 'rel', 'target']}

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", posts=posts)

@app.route("/post", methods=["POST"])
def post():
    text = request.form.get("text", "")
    # Option A: fully escape (plain text)
    # safe_text = markupsafe.escape(text)

    # Option B: sanitize but allow a small whitelist (use if you want limited HTML)
    safe_text = bleach.clean(text, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=True)

    posts.append(safe_text)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
