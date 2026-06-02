from flask import Blueprint, render_template, redirect, url_for, session

admin = Blueprint("admin", __name__)

@admin.route("/dashboard")
def dashboard():

    print("SESSION IN DASHBOARD:", dict(session))

    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    return render_template("admin_dash.html")