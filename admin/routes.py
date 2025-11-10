from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from models import Admin, Users, Lyrics, StateFold  
import logging
logging.basicConfig(level=logging.DEBUG)

admin_bp = Blueprint(
    'admin', __name__,
    template_folder="templates",
    static_folder='static',
    static_url_path='/admin'
)

PER_PAGE = 4


@admin_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    # return render_template('admin_dashboard.html')
    if request.method == 'GET':
        return render_template('admin_login.html')

    # POST
    admin_name = request.form.get('admin_name', '').strip()
    password = request.form.get('password', '')

    if not admin_name or not password:
        flash('Please provide username and password', 'warning')
        return render_template('admin_login.html'), 400

    admin_user = Admin.query.filter_by(admin_name=admin_name).first()
    if admin_user and check_password_hash(admin_user.password, password):
        # login_user(admin_user)
        return redirect(url_for('admin.admin_dashboard'))
        # return render_template('admin_dashboard.html')
        # return "<h1>hello word</h1>"

    flash("Invalid username or password", 'danger')
    return render_template('admin_login.html'), 401


@admin_bp.route('/admin/dashboard/<page>', methods=['GET'])
@login_required
def admin_dashboard(page=1):
    page = int(page)
    songs = Lyrics.query.all()
    PER_PAGE = int(len(songs)/2)
    print(PER_PAGE)
    # page = request.args.get('page', 1, type=int)
    start = (page - 1) * PER_PAGE
    end = start + PER_PAGE
    # total_pages = len(songs) + PER_PAGE - 1 // PER_PAGE
    total_pages = len(songs)//PER_PAGE + 1

    logging.debug(start)
    logging.debug(end)
    logging.debug( list(songs[start:end]))

    logging

    songs = songs[start:end]



  
    total_users = Users.query.count()
    total_songs = Lyrics.query.count()
    total_drafts = StateFold.query.count()
    # print(f'number of users {total_users}')
    
    return render_template('admin_dashboard.html', total_users=total_users, total_songs=total_songs, total_drafts=total_drafts, songs=songs, total_pages=total_pages, page=page)


@admin_bp.route('/admin/logout', methods=['POST', 'GET'])
@login_required
def admin_logout():
    logout_user()
    return redirect(url_for('admin.admin_login'))


