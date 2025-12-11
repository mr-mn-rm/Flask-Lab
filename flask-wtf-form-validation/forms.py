from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, Regexp, ValidationError
import re

class SignupForm(FlaskForm):
    first_name = StringField('First Name', validators=[
        DataRequired(message="First name is required."),
        Regexp(r'^[A-Za-z]', message="First name must start with an alphabet.")
    ])
    last_name = StringField('Last Name', validators=[
        DataRequired(message="Last name is required."),
        Regexp(r'^[A-Za-z]', message="Last name must start with an alphabet.")
    ])
    username = StringField('Username', validators=[
        DataRequired(message="Username is required."),
        Regexp(r'^[A-Za-z][A-Za-z0-9]*$', message="Username must start with a letter and contain only letters and numbers.")
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message="Password is required."),
        Length(min=6, message="Password must be at least 6 characters.")
    ])
    submit = SubmitField('Sign Up')

    def validate_password(self, field):
        password = field.data
        if (not re.search(r'[A-Z]', password) or
            not re.search(r'[a-z]', password) or
            not re.search(r'\d', password) or
            not re.search(r'[!@#$%^&*(),.?":{}|<>]', password)):
            raise ValidationError("Password must include uppercase, lowercase, number, and special character.")

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[
        DataRequired(message="Username is required."),
        Regexp(r'^[A-Za-z][A-Za-z0-9]*$', message="Username must start with a letter and contain only letters and numbers.")
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message="Password is required.")
    ])
    submit = SubmitField('Login')
