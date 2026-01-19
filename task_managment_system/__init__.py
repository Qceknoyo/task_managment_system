"""
The flask application package.
"""

from flask import Flask,render_template
import os


app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['TEMPLATES_AUTO_RELOAD'] = True
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
from task_managment_system import views
