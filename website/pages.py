from flask import Blueprint, render_template

pages = Blueprint('pages', __name__)

@pages.route('/')
def home():
	return render_template('base.html')

@pages.route('/portfolio')
def portfolio():
	return "<h1>Portfolio</h1>"