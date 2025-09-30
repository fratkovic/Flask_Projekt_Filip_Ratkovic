from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, IntegerField, TextAreaField, DecimalField, DateField, TimeField, FileField
from wtforms.validators import DataRequired, Email

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class ReservationForm(FlaskForm):
    name = StringField('Ime', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    date = DateField('Datum', format='%Y-%m-%d', validators=[DataRequired()])
    time = TimeField('Vrijeme', format='%H:%M', validators=[DataRequired()])
    guests = IntegerField('Broj osoba', validators=[DataRequired()]) 
    submit = SubmitField('Rezerviraj Termin') 

class EditTrainingForm(FlaskForm): 
    name = StringField('Naziv Usluge/Treninga', validators=[DataRequired()])
    description = TextAreaField('Opis', validators=[DataRequired()])
    price = DecimalField('Cijena (€)', validators=[DataRequired()])
    image = FileField('Slika')
    submit = SubmitField('Spremi promjene')