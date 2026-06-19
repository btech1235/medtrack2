from flask import Flask, render_to_response, request, redirect, url_for, flash
import os
from aws_utils import save_appointment, get_appointments

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'medtrack_secret_key')

@app.route('/')
def index():
    return render_to_response('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Authentication logic here
        flash('Login successful!', 'success')
        return redirect(url_for('patient_dashboard'))
    return render_to_response('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Registration logic here
        flash('Registration successful!', 'success')
        return redirect(url_for('login'))
    return render_to_response('register.html')

@app.route('/patient/dashboard')
def patient_dashboard():
    return render_to_response('patient_dashboard.html')

@app.route('/doctor/dashboard')
def doctor_dashboard():
    return render_to_response('doctor_dashboard.html')

@app.route('/book-appointment', methods=['GET', 'POST'])
def book_appointment():
    if request.method == 'POST':
        # Booking logic here
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('patient_dashboard'))
    return render_to_response('book_appointment.html')

@app.route('/search')
def search():
    return render_to_response('search_results.html')

@app.route('/appointment/<int:id>')
def view_appointment(id):
    return render_to_response('view_appointment.html')

if __name__ == '__main__':
    app.run(debug=True)
