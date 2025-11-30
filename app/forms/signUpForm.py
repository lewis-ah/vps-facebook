from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, Email

class SignupForm(FlaskForm):
    fullname = StringField("Full Name", validators=[
        DataRequired(),
        Length(min=2, max=100)
    ])
    email = StringField("Email", validators=[
        DataRequired(),
        Email(),
        Length(max=120)
    ])
    username = StringField("Username", validators=[
        DataRequired(),
        Length(min=5, max=80)
    ])
    password = PasswordField("New Password", validators=[
        DataRequired(),
        EqualTo("confirm", message="Passwords must match."),
        Length(min=8)
    ])
    confirm = PasswordField("Confirm Password", validators=[
        DataRequired(),
        Length(min=8)
    ])
    agreement = BooleanField("I agree to the Terms and Conditions", validators=[
        DataRequired()
    ])
    submit = SubmitField("Sign Up")


