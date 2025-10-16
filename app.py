from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from db import db, cursor 
from flask_bcrypt import Bcrypt

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for session management

# Initialize Bcrypt for password hashing
bcrypt = Bcrypt(app)

# -----------------------
# ROUTES
# -----------------------

# Home route redirects to login or events
@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('events'))
    return redirect(url_for('login'))

# 1️⃣ Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        email = request.form['email'].strip()
        password = request.form['password']

        # Check if username already exists
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        existing_user = cursor.fetchone()
        if existing_user:
            return render_template('register.html', message="Username already exists")

        # Hash the password
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        # Insert new user
        cursor.execute("INSERT INTO users (username, email, password) VALUES (%s,%s,%s)",
                       (username, email, hashed_password))
        db.commit()
        return redirect(url_for('login'))

    return render_template('register.html')


# 2️⃣ Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        # Check if user exists
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cursor.fetchone()
        if user and bcrypt.check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('events'))
        else:
            return render_template('login.html', message="Invalid username or password")

    return render_template('login.html')


# 3️⃣ Logout
@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    return redirect(url_for('login'))


# 4️⃣ Events Dashboard
@app.route('/events')
def events():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('events.html')


# 5️⃣ Add Event (POST request)
@app.route('/add_event', methods=['POST'])
def add_event():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Login required'})

    data = request.get_json()
    event_name = data.get('event_name').strip()
    event_date = data.get('event_date')

    cursor.execute("INSERT INTO events (user_id, event_name, event_date) VALUES (%s,%s,%s)",
                   (session['user_id'], event_name, event_date))
    db.commit()
    return jsonify({'success': True})


# 6️⃣ Get Events (for logged-in user)
@app.route('/get_events')
def get_events():
    if 'user_id' not in session:
        return jsonify([])

    cursor.execute("SELECT * FROM events WHERE user_id=%s ORDER BY event_date ASC", (session['user_id'],))
    events = cursor.fetchall()
    return jsonify(events)


# 7️⃣ Delete Event
@app.route('/delete_event/<int:event_id>', methods=['POST'])
def delete_event(event_id):
    if 'user_id' not in session:
        return jsonify({'success': False})

    # Ensure the event belongs to the logged-in user
    cursor.execute("DELETE FROM events WHERE id=%s AND user_id=%s", (event_id, session['user_id']))
    db.commit()
    return jsonify({'success': True})


# Run the Flask app
if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=True)
