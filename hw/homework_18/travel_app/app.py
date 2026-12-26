import os

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager,login_user,logout_user,login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# login_manager = LoginManager(app)
# login_manager.init_app(app)
# login_manager.login_view = 'login'
# login_manager.login_message = "Please log in to access this page."
# login_manager.login_message_category = 'info'
TOURS = [
    {
        "name": "Journey through the Alps",
        "city": "Innsbruck",
        "description": "Mountain walk with an experienced guide.",
        "price": 150,
        "date": "15.01.2027"
    },
    {
        "name": "Secrets of Old Prague",
        "city": "Prague",
        "description": "Guided tour of the historic city center.",
        "price": 65,
        "date": "20.01.2027"
    },
    {
        "name": "Pottery Masterclass",
        "city": "Lisbon",
        "description": "Create your own unique piece from clay.",
        "price": 80,
        "date": "25.01.2027"
    },
    {
        "name": "Walk through Barcelona",
        "city": "Barcelona",
        "description": "Introduction to the history and culture of the city.",
        "price": 90,
        "date": "30.01.2027"
    }
]

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/tours')
def tours():
    return render_template('tours.html', tours=TOURS)
@app.route('/booking', methods=['GET', 'POST'])
def booking():
    message = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        selected_tour = request.form.get('tour')
        people = request.form.get('people')
        print(name, email, selected_tour, people)
        message = f"Thank you, {name}! Your booking request. {selected_tour} has been received."
    return render_template('booking.html',tours=TOURS, message=message)
@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)