from flask import Blueprint, render_template, redirect, url_for, session

user = Blueprint("user", __name__)

@user.route("/dashboard")
def dashboard():

    print("SESSION IN DASHBOARD:", dict(session))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    return render_template("user_dash.html")