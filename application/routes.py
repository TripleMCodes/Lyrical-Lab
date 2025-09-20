from flask import render_template, request, redirect, url_for, flash
from flask import Blueprint, render_template
from models import Users
import logging
logging.basicConfig(level=logging.DEBUG)

home = Blueprint('home', __name__, template_folder="templates", static_folder='static', static_url_path='/')

@home.route('/')
@home.route('/Home')
def index():
    return render_template('index.html')

@home.route('/word search')
def word_search():
    return render_template('word_search.html')

