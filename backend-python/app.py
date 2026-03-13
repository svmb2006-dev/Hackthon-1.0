from flask import Flask, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from authlib.integrations.flask_client import OAuth
from controllers.text_controller import TextController
from controllers.adaptive_controller import AdaptiveController
from controllers.focus_controller import FocusController

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this to a random key
CORS(app)

oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=os.getenv('GOOGLE_CLIENT_ID'),
    client_secret=os.getenv('GOOGLE_CLIENT_SECRET'),
    access_token_url='https://accounts.google.com/o/oauth2/token',
    access_token_params=None,
    authorize_url='https://accounts.google.com/o/oauth2/auth',
    authorize_params=None,
    api_base_url='https://www.googleapis.com/oauth2/v1/',
    client_kwargs={'scope': 'openid email profile'},
)

def get_db():
    conn = sqlite3.connect('users.db')
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)')
        conn.execute('CREATE TABLE IF NOT EXISTS user_settings (email TEXT PRIMARY KEY, dyslexia INTEGER DEFAULT 0, adhd INTEGER DEFAULT 0)')
        conn.commit()

init_db()

text_controller = TextController()
adaptive_controller = AdaptiveController()
focus_controller = FocusController()

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    hashed_password = generate_password_hash(password)
    try:
        with get_db() as conn:
            conn.execute('INSERT INTO users (email, password) VALUES (?, ?)', (email, hashed_password))
            conn.commit()
        return jsonify({'message': 'User registered successfully'})
    except sqlite3.IntegrityError:
        return jsonify({'error': 'User already exists'}), 400

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    with get_db() as conn:
        user = conn.execute('SELECT password FROM users WHERE email = ?', (email,)).fetchone()
    if user and check_password_hash(user[0], password):
        session['user'] = email
        return jsonify({'message': 'Logged in successfully'})
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return jsonify({'message': 'Logged out'})

@app.route('/login/google')
def login_google():
    redirect_uri = url_for('auth_google', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/auth/google')
def auth_google():
    token = google.authorize_access_token()
    user_info = google.get('userinfo').json()
    email = user_info['email']
    # Check if user exists, if not, register
    with get_db() as conn:
        existing = conn.execute('SELECT email FROM users WHERE email = ?', (email,)).fetchone()
        if not existing:
            # For Google, no password, perhaps set a dummy
            conn.execute('INSERT INTO users (email, password) VALUES (?, ?)', (email, 'google_oauth'))
            conn.commit()
    session['user'] = email
    return redirect('http://localhost:8000')  # Redirect back to frontend

@app.route('/user')
def get_user():
    if 'user' in session:
        return jsonify({'email': session['user']})
    return jsonify({'error': 'Not logged in'}), 401

@app.route('/api/simplify/simplify', methods=['POST'])
def simplify_text():
    try:
        data = request.get_json()
        text = data.get('text')
        if not text:
            return jsonify({'error': 'Text input is required.'}), 400
        profile = {'dyslexia': False, 'adhd': False}
        if 'user' in session:
            email = session['user']
            with get_db() as conn:
                settings = conn.execute('SELECT dyslexia, adhd FROM user_settings WHERE email = ?', (email,)).fetchone()
                if settings:
                    profile['dyslexia'] = bool(settings[0])
                    profile['adhd'] = bool(settings[1])
        simplified_text = text_controller.simplify_text(text, profile)
        return jsonify({'result': simplified_text})
    except Exception as e:
        return jsonify({'error': 'An error occurred while simplifying text.'}), 500

@app.route('/api/adaptive/toggle-dyslexia', methods=['POST'])
def toggle_dyslexia():
    if 'user' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    email = session['user']
    with get_db() as conn:
        current = conn.execute('SELECT dyslexia FROM user_settings WHERE email = ?', (email,)).fetchone()
        if current:
            new_val = 1 - current[0]
            conn.execute('UPDATE user_settings SET dyslexia = ? WHERE email = ?', (new_val, email))
        else:
            conn.execute('INSERT INTO user_settings (email, dyslexia) VALUES (?, 1)', (email,))
        conn.commit()
    return jsonify({'message': 'Dyslexia profile toggled'})

@app.route('/api/adaptive/settings', methods=['GET'])
def get_settings():
    if 'user' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    email = session['user']
    with get_db() as conn:
        settings = conn.execute('SELECT dyslexia, adhd FROM user_settings WHERE email = ?', (email,)).fetchone()
        if settings:
            return jsonify({'dyslexia': bool(settings[0]), 'adhd': bool(settings[1])})
        else:
            return jsonify({'dyslexia': False, 'adhd': False})

@app.route('/api/focus/start', methods=['POST'])
def start_focus():
    focus_controller.start_timer()
    return jsonify({'message': 'Focus timer started'})

@app.route('/api/focus/stop', methods=['POST'])
def stop_focus():
    focus_controller.stop_timer()
    return jsonify({'message': 'Focus timer stopped'})

@app.route('/api/focus/nudge', methods=['POST'])
def nudge():
    # Placeholder for nudge logic
    return jsonify({'message': 'Nudge sent'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)