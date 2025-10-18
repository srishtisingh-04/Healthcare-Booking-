from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__, template_folder='templates')
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///healthcare_test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    queue_position = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref=db.backref('appointments', lazy=True))

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/book', methods=['GET', 'POST'])
def book_appointment():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        appointment_date = request.form['appointment_date']
        appointment_time = request.form['appointment_time']
        
        # Check if patient exists, if not create
        patient = Patient.query.filter_by(email=email).first()
        if not patient:
            patient = Patient(name=name, email=email, phone=phone)
            db.session.add(patient)
            db.session.commit()
        
        # Create appointment
        appointment = Appointment(
            patient_id=patient.id,
            appointment_date=datetime.strptime(appointment_date, '%Y-%m-%d').date(),
            appointment_time=datetime.strptime(appointment_time, '%H:%M').time()
        )
        
        # Calculate queue position
        same_date_appointments = Appointment.query.filter_by(
            appointment_date=appointment.appointment_date
        ).count()
        appointment.queue_position = same_date_appointments + 1
        
        db.session.add(appointment)
        db.session.commit()
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('view_appointments', email=email))
    
    return render_template('book.html')

@app.route('/view/<email>')
def view_appointments(email):
    patient = Patient.query.filter_by(email=email).first()
    if not patient:
        flash('Patient not found!', 'error')
        return redirect(url_for('index'))
    
    appointments = Appointment.query.filter_by(patient_id=patient.id).order_by(
        Appointment.appointment_date.desc()
    ).all()
    
    return render_template('view.html', patient=patient, appointments=appointments)

@app.route('/admin')
def admin_dashboard():
    today = datetime.now().date()
    appointments = Appointment.query.filter_by(appointment_date=today).order_by(
        Appointment.queue_position
    ).all()
    
    return render_template('admin.html', appointments=appointments, today=today)

@app.route('/admin/update_status/<int:appointment_id>', methods=['POST'])
def update_status(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    new_status = request.form['status']
    appointment.status = new_status
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/api/queue')
def get_queue():
    today = datetime.now().date()
    appointments = Appointment.query.filter_by(
        appointment_date=today,
        status='scheduled'
    ).order_by(Appointment.queue_position).all()
    
    queue_data = []
    for apt in appointments:
        queue_data.append({
            'id': apt.id,
            'patient_name': apt.patient.name,
            'time': apt.appointment_time.strftime('%H:%M'),
            'position': apt.queue_position,
            'status': apt.status
        })
    
    return jsonify(queue_data)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
