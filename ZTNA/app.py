from flask import Flask, render_template, request, redirect, url_for, session
from utils.auth import verify_password, generate_otp, verify_otp
from utils.access_control import verify_device, verify_location, verify_role
from models.user import get_user
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = get_user(username)

        if user and verify_password(password, user['password']):
            session['username'] = username
            session['otp'] = generate_otp()
            print("Device Info:", request.user_agent.string)
            print("IP Address:", request.remote_addr)
            return render_template('mfa.html', otp=session['otp'])
        else:
            return 'Invalid username or password'
    return render_template('login.html')

@app.route('/verify_otp', methods=['POST'])
def verify_otp_route():
    input_otp = request.form['otp']
    if verify_otp(input_otp, session['otp']):
        username = session['username']
        user = get_user(username)

        if verify_device(request, user) and verify_location(request, user) and verify_role(user):
            return redirect(url_for('dashboard'))
        else:
            return redirect(url_for('unauthorized'))
    else:
        return 'Invalid OTP'

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=session['username'])

@app.route('/unauthorized')
def unauthorized():
    return render_template('unauthorized.html')

if __name__ == '__main__':
    app.run(debug=True)