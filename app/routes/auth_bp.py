from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash

from app.forms.loginForm import LoginForm
from app.forms.signUpForm import SignupForm
from app.models.users import User
from app.extensions import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # Redirect if already logged in
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))
    
    form = LoginForm()
    errors = []

    if form.validate_on_submit():
        # Try to find user by email or username
        user = User.query.filter(
            (User.email == form.email.data) | (User.username == form.email.data)
        ).first()
        
        if user and check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get("next")
            flash("Login successful!", "success")
            return redirect(next_page or url_for("main.home"))
        else:
            errors.append("Invalid email/username or password")
    elif form.errors:
        for field, error_list in form.errors.items():
            for error in error_list:
                errors.append(f"{field}: {error}")

    return render_template("auth/login.html", form=form, errors=errors)

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out successfully.", "info")
    return redirect(url_for("auth.login"))

@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    # Redirect if already logged in
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))
    
    form = SignupForm()
    errors = []
    success_msg = ""

    if form.validate_on_submit():
        # Check if username already exists
        existing_user = User.query.filter_by(username=form.username.data).first()
        if existing_user:
            errors.append("Username already exists. Please choose another one.")
        else:
            # Check if email already exists
            existing_email = User.query.filter_by(email=form.email.data).first()
            if existing_email:
                errors.append("Email already registered. Please use another email.")
            else:
                # Create new user
                user = User(
                    username=form.username.data,
                    fullname=form.fullname.data,
                    email=form.email.data,
                    password=generate_password_hash(form.password.data)
                )
                db.session.add(user)
                db.session.commit()
                success_msg = "Account created successfully! You can now log in."
                flash("Account created successfully! Please log in.", "success")
                return redirect(url_for("auth.login"))
    elif form.errors:
        for field, error_list in form.errors.items():
            for error in error_list:
                errors.append(f"{field}: {error}")

    return render_template("auth/signup.html", form=form, errors=errors, success_msg=success_msg)


