from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Email

class LoginForm(FlaskForm):
    email = StringField("Email or Phone", validators=[
        DataRequired(),
    ])

    password = PasswordField("Password", validators=[
        DataRequired(),
    ])
    
    remember = BooleanField("Keep me logged in")
    submit = SubmitField("Log In")


