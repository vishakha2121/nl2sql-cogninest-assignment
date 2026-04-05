import sqlite3
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

def create_tables(conn):
    cursor = conn.cursor()
    
    # Patients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            date_of_birth DATE,
            gender TEXT,
            city TEXT,
            registered_date DATE
        )
    ''')
    
    # Doctors table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT,
            department TEXT,
            phone TEXT
        )
    ''')
    
    # Appointments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor_id INTEGER,
            appointment_date DATETIME,
            status TEXT,
            notes TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients(id),
            FOREIGN KEY (doctor_id) REFERENCES doctors(id)
        )
    ''')
    
    # Treatments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS treatments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            appointment_id INTEGER,
            treatment_name TEXT,
            cost REAL,
            duration_minutes INTEGER,
            FOREIGN KEY (appointment_id) REFERENCES appointments(id)
        )
    ''')
    
    # Invoices table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            invoice_date DATE,
            total_amount REAL,
            paid_amount REAL,
            status TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients(id)
        )
    ''')
    
    conn.commit()

def insert_doctors(conn):
    doctors = [
        ("Dr. Rajesh Kumar", "Cardiology", "Cardiology", "9876543210"),
        ("Dr. Priya Sharma", "Dermatology", "Dermatology", "9876543211"),
        ("Dr. Amit Patel", "Orthopedics", "Orthopedics", "9876543212"),
        ("Dr. Sneha Reddy", "General", "General Medicine", "9876543213"),
        ("Dr. Vikram Singh", "Pediatrics", "Pediatrics", "9876543214"),
        ("Dr. Neha Gupta", "Cardiology", "Cardiology", "9876543215"),
        ("Dr. Anil Desai", "Dermatology", "Dermatology", "9876543216"),
        ("Dr. Pooja Mehta", "Orthopedics", "Orthopedics", "9876543217"),
        ("Dr. Sanjay Verma", "General", "General Medicine", "9876543218"),
        ("Dr. Kavita Nair", "Pediatrics", "Pediatrics", "9876543219"),
        ("Dr. Rohan Joshi", "Cardiology", "Cardiology", "9876543220"),
        ("Dr. Meera Iyer", "Dermatology", "Dermatology", "9876543221"),
        ("Dr. Suresh Menon", "Orthopedics", "Orthopedics", "9876543222"),
        ("Dr. Anjali Kapoor", "General", "General Medicine", "9876543223"),
        ("Dr. Rahul Khanna", "Pediatrics", "Pediatrics", "9876543224"),
    ]
    
    cursor = conn.cursor()
    cursor.executemany(
        "INSERT INTO doctors (name, specialization, department, phone) VALUES (?, ?, ?, ?)",
        doctors
    )
    conn.commit()

def insert_patients(conn, num_patients=200):
    cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow"]
    genders = ["M", "F"]
    
    patients = []
    for _ in range(num_patients):
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = fake.email() if random.random() > 0.2 else None
        phone = fake.phone_number() if random.random() > 0.1 else None
        date_of_birth = fake.date_of_birth(minimum_age=18, maximum_age=80)
        gender = random.choice(genders)
        city = random.choice(cities)
        registered_date = fake.date_between(start_date='-2y', end_date='today')
        
        patients.append((first_name, last_name, email, phone, date_of_birth, gender, city, registered_date))
    
    cursor = conn.cursor()
    cursor.executemany(
        "INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, gender, city, registered_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        patients
    )
    conn.commit()

def insert_appointments(conn, num_appointments=500):
    statuses = ["Scheduled", "Completed", "Cancelled", "No-Show"]
    weights = [0.3, 0.5, 0.15, 0.05]
    
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM patients")
    patient_ids = [row[0] for row in cursor.fetchall()]
    
    cursor.execute("SELECT id FROM doctors")
    doctor_ids = [row[0] for row in cursor.fetchall()]
    
    appointments = []
    for _ in range(num_appointments):
        patient_id = random.choice(patient_ids)
        doctor_id = random.choice(doctor_ids)
        appointment_date = fake.date_time_between(start_date='-1y', end_date='+30d')
        status = random.choices(statuses, weights=weights)[0]
        notes = fake.sentence() if random.random() > 0.7 else None
        
        appointments.append((patient_id, doctor_id, appointment_date, status, notes))
    
    cursor.executemany(
        "INSERT INTO appointments (patient_id, doctor_id, appointment_date, status, notes) VALUES (?, ?, ?, ?, ?)",
        appointments
    )
    conn.commit()

def insert_treatments(conn, num_treatments=350):
    treatments_list = [
        "ECG", "Blood Test", "X-Ray", "MRI", "CT Scan", "Ultrasound",
        "Physical Therapy", "Dermatology Consultation", "Vaccination",
        "Surgery Consultation", "Dental Checkup", "Eye Examination"
    ]
    
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM appointments WHERE status = 'Completed'")
    appointment_ids = [row[0] for row in cursor.fetchall()]
    
    treatments = []
    for _ in range(min(num_treatments, len(appointment_ids))):
        appointment_id = random.choice(appointment_ids)
        treatment_name = random.choice(treatments_list)
        cost = round(random.uniform(500, 5000), 2)
        duration = random.randint(15, 120)
        
        treatments.append((appointment_id, treatment_name, cost, duration))
    
    cursor.executemany(
        "INSERT INTO treatments (appointment_id, treatment_name, cost, duration_minutes) VALUES (?, ?, ?, ?)",
        treatments
    )
    conn.commit()

def insert_invoices(conn, num_invoices=300):
    statuses = ["Paid", "Pending", "Overdue"]
    weights = [0.6, 0.3, 0.1]
    
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM patients")
    patient_ids = [row[0] for row in cursor.fetchall()]
    
    invoices = []
    for _ in range(num_invoices):
        patient_id = random.choice(patient_ids)
        invoice_date = fake.date_between(start_date='-1y', end_date='today')
        total_amount = round(random.uniform(500, 10000), 2)
        status = random.choices(statuses, weights=weights)[0]
        
        if status == "Paid":
            paid_amount = total_amount
        elif status == "Pending":
            paid_amount = 0
        else:
            paid_amount = round(random.uniform(0, total_amount * 0.5), 2)
        
        invoices.append((patient_id, invoice_date, total_amount, paid_amount, status))
    
    cursor.executemany(
        "INSERT INTO invoices (patient_id, invoice_date, total_amount, paid_amount, status) VALUES (?, ?, ?, ?, ?)",
        invoices
    )
    conn.commit()

def setup_database():
    conn = sqlite3.connect("clinic.db")
    
    create_tables(conn)
    insert_doctors(conn)
    insert_patients(conn, 200)
    insert_appointments(conn, 500)
    insert_treatments(conn, 350)
    insert_invoices(conn, 300)
    
    conn.close()
    
    print("✅ Database setup complete!")
    print("📊 Statistics:")
    print("   - 15 Doctors inserted")
    print("   - 200 Patients inserted")
    print("   - 500 Appointments inserted")
    print("   - 350 Treatments inserted")
    print("   - 300 Invoices inserted")

if __name__ == "__main__":
    setup_database()