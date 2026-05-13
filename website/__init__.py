from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

def create_app() -> Flask:
	app = Flask(__name__)
	app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

	from .pages import pages

	app.register_blueprint(pages)
	return app