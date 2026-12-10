from flask import Flask, request, jsonify
import sqlite3
import json

app = Flask(__name__)
DB = 'hospital.db'

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS patients (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, gender TEXT, phone TEXT, email TEXT, blood_group TEXT, address TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS doctors (id INTEGER PRIMARY KEY, name TEXT, specialization TEXT, department TEXT, phone TEXT, email TEXT, experience INTEGER, qualification TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS appointments (id INTEGER PRIMARY KEY, patient_name TEXT, doctor_name TEXT, department TEXT, date TEXT, time TEXT, status TEXT, reason TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS departments (id INTEGER PRIMARY KEY, name TEXT, head TEXT, floor INTEGER, beds INTEGER, description TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS billing (id INTEGER PRIMARY KEY, patient_name TEXT, date TEXT, consultation_fee REAL, medicine_cost REAL, lab_cost REAL, room_charges REAL, other_charges REAL, total_amount REAL, payment_method TEXT)')
    conn.commit()
    conn.close()

def query_db(query, args=(), one=False):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(query, args)
    rv = cur.fetchall()
    conn.commit()
    conn.close()
    return (dict(rv[0]) if rv else None) if one else [dict(row) for row in rv]

@app.route('/api/patients', methods=['GET', 'POST'])
def patients():
    if request.method == 'POST':
        data = request.json
        query_db('INSERT INTO patients (name, age, gender, phone, email, blood_group, address) VALUES (?, ?, ?, ?, ?, ?, ?)',
                 [data['name'], data['age'], data['gender'], data['phone'], data.get('email'), data.get('blood_group'), data.get('address')])
        return jsonify({'message': 'Patient added'})
    return jsonify(query_db('SELECT * FROM patients'))

@app.route('/api/patients/<int:id>', methods=['DELETE'])
def delete_patient(id):
    query_db('DELETE FROM patients WHERE id = ?', [id])
    return jsonify({'message': 'Deleted'})

@app.route('/api/doctors', methods=['GET', 'POST'])
def doctors():
    if request.method == 'POST':
        data = request.json
        query_db('INSERT INTO doctors (name, specialization, department, phone, email, experience, qualification) VALUES (?, ?, ?, ?, ?, ?, ?)',
                 [data['name'], data['specialization'], data['department'], data['phone'], data['email'], data['experience'], data.get('qualification')])
        return jsonify({'message': 'Doctor added'})
    return jsonify(query_db('SELECT * FROM doctors'))

@app.route('/api/doctors/<int:id>', methods=['DELETE'])
def delete_doctor(id):
    query_db('DELETE FROM doctors WHERE id = ?', [id])
    return jsonify({'message': 'Deleted'})

@app.route('/api/appointments', methods=['GET', 'POST'])
def appointments():
    if request.method == 'POST':
        data = request.json
        query_db('INSERT INTO appointments (patient_name, doctor_name, department, date, time, status, reason) VALUES (?, ?, ?, ?, ?, ?, ?)',
                 [data['patient_name'], data['doctor_name'], data['department'], data['date'], data['time'], data.get('status', 'Scheduled'), data['reason']])
        return jsonify({'message': 'Appointment booked'})
    return jsonify(query_db('SELECT * FROM appointments'))

@app.route('/api/appointments/<int:id>', methods=['DELETE'])
def delete_appointment(id):
    query_db('DELETE FROM appointments WHERE id = ?', [id])
    return jsonify({'message': 'Deleted'})

@app.route('/api/departments', methods=['GET', 'POST'])
def departments():
    if request.method == 'POST':
        data = request.json
        query_db('INSERT INTO departments (name, head, floor, beds, description) VALUES (?, ?, ?, ?, ?)',
                 [data['name'], data['head'], data['floor'], data['beds'], data.get('description')])
        return jsonify({'message': 'Department added'})
    return jsonify(query_db('SELECT * FROM departments'))

@app.route('/api/departments/<int:id>', methods=['DELETE'])
def delete_department(id):
    query_db('DELETE FROM departments WHERE id = ?', [id])
    return jsonify({'message': 'Deleted'})

@app.route('/api/billing', methods=['GET', 'POST'])
def billing():
    if request.method == 'POST':
        data = request.json
        total = float(data['consultation_fee']) + float(data['medicine_cost']) + float(data['lab_cost']) + float(data['room_charges']) + float(data.get('other_charges', 0))
        query_db('INSERT INTO billing (patient_name, date, consultation_fee, medicine_cost, lab_cost, room_charges, other_charges, total_amount, payment_method) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                 [data['patient_name'], data['date'], data['consultation_fee'], data['medicine_cost'], data['lab_cost'], data['room_charges'], data.get('other_charges', 0), total, data['payment_method']])
        return jsonify({'message': 'Bill generated'})
    return jsonify(query_db('SELECT * FROM billing'))

@app.route('/api/billing/<int:id>', methods=['DELETE'])
def delete_bill(id):
    query_db('DELETE FROM billing WHERE id = ?', [id])
    return jsonify({'message': 'Deleted'})

@app.route('/api/stats')
def stats():
    patients = query_db('SELECT COUNT(*) as count FROM patients', one=True)
    doctors = query_db('SELECT COUNT(*) as count FROM doctors', one=True)
    appointments = query_db('SELECT COUNT(*) as count FROM appointments', one=True)
    departments = query_db('SELECT COUNT(*) as count FROM departments', one=True)
    return jsonify({
        'patients': patients['count'] if patients else 0,
        'doctors': doctors['count'] if doctors else 0,
        'appointments': appointments['count'] if appointments else 0,
        'departments': departments['count'] if departments else 0
    })

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)
