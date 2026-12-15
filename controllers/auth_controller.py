from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.user_model import get_user_by_email, create_applicant, authenticate_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        qualification = request.form.get("qualification", "").strip()

        # Check if any field is empty
        if not name or not email or not password or not qualification:
            flash("All fields are required.", "error")
            return render_template("register.html")

        # Check email format
        if "@" not in email:
            flash("Please enter a valid email address.", "error")
            return render_template("register.html")

        # Check whether email already exists
        existing_user = get_user_by_email(email)

        if existing_user:
            flash("Email already registered.", "error")
            return render_template("register.html")

        # Create new applicant
        create_applicant(
            name,
            email,
            password,
            qualification
        )

        flash(
            "Registration successful. Please login to continue.",
            "success"
        )

        return render_template("register.html")

    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        # Check if fields are empty
        if not email or not password:
            flash("Email and password are required.", "error")
            return render_template("login.html")

        user = authenticate_user(email, password)
        if not user:
            flash("Invalid email or password.", "error")
            return render_template("login.html")

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        session["role"] = user["role"]
        if user["role"] == "HR Manager":
            return redirect(url_for("dashboard.hr_dashboard"))
        return redirect(url_for("dashboard.applicant_dashboard"))

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    session.modified = True
    return redirect(url_for("auth.login"))