from flask import Blueprint, render_template, request, redirect
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

main = Blueprint("main", __name__)

# LOGIN PAGE
@main.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            return redirect("/")

        return "Invalid username or password"

    return render_template("login.html")


# DASHBOARD
@main.route("/")
@login_required
def dashboard():

    users = User.query.all()

    return render_template("dashboard.html", users=users)


# LOGOUT
@main.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect("/login")


# CREATE USER
@main.route("/create", methods=["POST"])
@login_required
def create_user():

    username = request.form["username"]
    password = request.form["password"]

    hashed_password = generate_password_hash(password)

    user = User(username=username, password=hashed_password)

    db.session.add(user)
    db.session.commit()

    return redirect("/")


# DELETE USER
@main.route("/delete/<id>")
@login_required
def delete_user(id):

    user = db.session.get(User, id)

    db.session.delete(user)
    db.session.commit()

    return redirect("/")