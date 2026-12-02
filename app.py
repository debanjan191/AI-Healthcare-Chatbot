
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

from database import get_db, create_tables
from chatbot import get_response

app = Flask(__name__)

app.secret_key = "change-this-before-deployment"

create_tables()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        try:
            conn.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, generate_password_hash(password))
            )

            conn.commit()
            return redirect("/login")

        except Exception:
            return "Registration failed. Check your email or details."

        finally:
            conn.close()

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect("/chat")

        return "Invalid email or password."

    return render_template("login.html")


# Chat page
@app.route("/chat")
def chat():

    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()

    history = conn.execute(
        "SELECT * FROM chats WHERE user_id = ? ORDER BY id",
        (session["user_id"],)
    ).fetchall()

    conn.close()

    return render_template(
        "chat.html",
        history=history
    )


# Send message
@app.route("/send", methods=["POST"])
def send():

    if "user_id" not in session:
        return redirect("/login")

    message = request.form.get("message", "").strip()

    if not message or len(message) > 500:
        return redirect("/chat")

    response = get_response(message)

    conn = get_db()

    conn.execute(
        "INSERT INTO chats (user_id, message, response) VALUES (?, ?, ?)",
        (session["user_id"], message, response)
    )

    conn.commit()
    conn.close()

    return redirect("/chat")


# Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
