import json
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, url_for
from pymongo import MongoClient

# Read MONGO_URI (MongoDB Atlas connection string) from the .env file
load_dotenv()

app = Flask(__name__)
app.json.sort_keys = False  # keep the same key order as data.json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "flask_assignment")


def get_collection():
    """Connect to MongoDB Atlas and return the 'submissions' collection."""
    if not MONGO_URI:
        raise RuntimeError("MONGO_URI is not set. Add it to the .env file.")
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    return client[DB_NAME]["submissions"]


# ---------- JSON API route ----------
@app.route("/api")
def api():
    # The data is stored in a backend file (data.json); read it and send it as JSON
    with open(DATA_FILE, "r") as file:
        data = json.load(file)
    return jsonify(data)


# ---------- To-Do page ----------
@app.route("/todo")
def todo():
    return render_template("todo.html")


# ---------- Form -> MongoDB Atlas ----------
@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not email:
            # Error: show it on the same page, no redirect
            return render_template("form.html", error="Name and email are required.",
                                   name=name, email=email)
        try:
            get_collection().insert_one({"name": name, "email": email})
        except Exception as e:
            # Error: show it on the same page, no redirect
            return render_template("form.html", error=f"Error: {e}", name=name, email=email)

        # Success: redirect to another page
        return redirect(url_for("success"))

    return render_template("form.html")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
