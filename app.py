from flask import Flask, redirect, url_for
from extensions import db
from routes.auth import auth
from routes.admin import admin
from routes.user import user
from routes.machine import machine_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///vaskeri.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = "dev-secret"  # REQUIRED for session

db.init_app(app)

app.register_blueprint(auth)
app.register_blueprint(machine_bp)

# Because both admin and user have a dashboard route, we need to differentiate them with url_prefix.
app.register_blueprint(admin, url_prefix="/admin") 
app.register_blueprint(user, url_prefix="/user")


@app.route("/")
def index():
    return redirect(url_for("auth.login"))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)