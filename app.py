from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cyphertalk.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_premium = db.Column(db.Boolean, default=False)

class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    file_url = db.Column(db.String(300))
    resource_type = db.Column(db.String(50))  # 'pyq', 'notes', 'semester'
    semester = db.Column(db.String(20))
    subject = db.Column(db.String(100))
    year = db.Column(db.Integer)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    uploader_id = db.Column(db.Integer, db.ForeignKey('user.id'))

class Mentor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    company = db.Column(db.String(200))
    position = db.Column(db.String(100))
    graduation_year = db.Column(db.Integer)
    bio = db.Column(db.Text)
    expertise = db.Column(db.String(200))
    is_available = db.Column(db.Boolean, default=True)

# Create tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'danger')
            return redirect(url_for('register'))
        
        # Create new user
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, email=email, password=hashed_password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_premium'] = user.is_premium
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials!', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'info')
    return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)

@app.route('/resources')
def resources():
    resources = Resource.query.order_by(Resource.uploaded_at.desc()).all()
    return render_template('resources.html', resources=resources)

@app.route('/pyq')
def pyq():
    pyqs = Resource.query.filter_by(resource_type='pyq').order_by(Resource.year.desc()).all()
    return render_template('pyq.html', pyqs=pyqs)

@app.route('/mentors')
def mentors():
    mentors_list = Mentor.query.filter_by(is_available=True).all()
    return render_template('mentors.html', mentors=mentors_list)

@app.route('/notes')
def notes():
    if 'user_id' not in session:
        flash('Please login to access notes!', 'warning')
        return redirect(url_for('login'))
    
    notes = Resource.query.filter_by(resource_type='notes').all()
    return render_template('notes.html', notes=notes)

@app.route('/upload', methods=['POST'])
def upload_resource():
    if 'user_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('login'))
    
    title = request.form['title']
    description = request.form['description']
    resource_type = request.form['resource_type']
    semester = request.form.get('semester', '')
    subject = request.form.get('subject', '')
    
    new_resource = Resource(
        title=title,
        description=description,
        resource_type=resource_type,
        semester=semester,
        subject=subject,
        uploader_id=session['user_id']
    )
    
    db.session.add(new_resource)
    db.session.commit()
    
    flash('Resource uploaded successfully!', 'success')
    return redirect(url_for('resources'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port='5000', debug=True)