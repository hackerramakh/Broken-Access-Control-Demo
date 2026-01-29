from flask import Flask, request, session

app = Flask(__name__)
app.secret_key = "secret"

users = {
    1: {"username": "rama", "role": "user"},
    2: {"username": "admin", "role": "admin"}
}

@app.route("/login")
def login():
    session["logged_in"] = True
    return "Logged in as normal user"

@app.route("/profile")
def profile():
    user_id = int(request.args.get("user_id"))
    user = users.get(user_id)
    return f"Username: {user['username']} | Role: {user['role']}"

@app.route("/admin")
def admin():
    if session.get("logged_in"):
        return "Welcome to admin panel"
    return "Access denied"

app.run(debug=True)
