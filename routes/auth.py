from flask import Blueprint, render_template, request, redirect, url_for, session
from services.auth_service import validate_login

auth = Blueprint("auth", __name__)

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        role = validate_login(username, password)

        print("ROLE RETURNED:", role)

        if role == "admin":
            session["role"] = role
            session.modified = True
            print("SESSION AFTER SET:", dict(session))
            return redirect(url_for("admin.dashboard"))

        elif role == "user":
            print("REDIRECTING TO USER DASHBOARD")
            session["role"] = role
            session.modified = True
            print("SESSION AFTER SET:", dict(session))
            return redirect(url_for("user.dashboard"))
        
        print("LOGIN FAILED")
        return render_template("login.html", error="Forkert login")
    
    return render_template("login.html")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))