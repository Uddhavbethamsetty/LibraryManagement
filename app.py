from flask import Flask, render_template

app = Flask(__name__)

# Login Page
@app.route("/")
def login():
    return render_template("login.html")

# Dashboard Page
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# Profile Page
@app.route("/profile")
def profile():
    return render_template("profile.html")

if __name__ == "__main__":
    app.run(debug=True)