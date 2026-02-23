from flask import Blueprint, render_template, request, redirect
from .models import User
from . import db, bcrypt
from flask_login import login_user

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        hashed_pw = bcrypt.generate_password_hash(request.form['password']).decode('utf-8')
        user = User(username=request.form['username'], password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        return redirect('/login')
    return render_template('register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    user = User.query.filter_by(username=request.form['username']).first()
    if user:
        login_user(user)
        return redirect('/products')
    return render_template('login.html')