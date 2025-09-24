from flask import render_template, request, redirect, url_for, flash
from flask import Blueprint, render_template
from models import Users
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, current_user, login_required
import logging
logging.basicConfig(level=logging.DEBUG)

authen = Blueprint('authen', __name__, template_folder="templates2", static_folder='static2')

@authen.route('/sign up', methods=['GET', 'POST'])
def sign_up():

    if request.method == 'GET':
        return render_template('signup.html')
    
    elif request.method == 'POST':
        from app import db
        artist_name = request.form.get('artistname')
        age = request.form.get('age')
        password = str(request.form.get('password'))
        confirm_password = str(request.form.get('confirm-password'))

        if password == confirm_password:
            hashed_password = generate_password_hash(password)
            
            user = Users(artist_name=artist_name, age=age, password=hashed_password)

            db.session.add(user)
            db.session.commit()
            login_user(user)
            return redirect(url_for('home.lyrical_lab'))
        else:
            flash("Password does not match password confirmation")
            return redirect(url_for('authen.sign_up'))

@authen.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        # from app import db
        artist_name = request.form.get('artist_name')
        password = str(request.form.get('password'))
        user = Users.query.filter(Users.artist_name == artist_name).first()

        logging.debug(f'form input name: {artist_name} password: {password}')

        logging.debug(f'user name: {user.artist_name} password: {user.password}')

        if user.artist_name == artist_name:
            if check_password_hash(user.password, password):
                login_user(user)
                return redirect(url_for('home.lyrical_lab'))
            else:
                flash('Incorrect password')
                return redirect(url_for('authen.login'))
        else:
            flash('Invalid user name')
            return redirect(url_for('authen.login'))

@authen.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('authen.login'))

