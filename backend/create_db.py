import sqlite3
import random

print("Creating database...")

conn = sqlite3.connect('app/core/database/clinic.db')
cursor = conn.cursor()

# Create tables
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

cursor.execute('''
    CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialization TEXT,
        department TEXT,
        phone TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        appointment_date DATETIME,
        status TEXT,
        notes TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS treatments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        appointment_id INTEGER,
        treatment_name TEXT,
        cost REAL,
        duration_minutes INTEGER
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        invoice_date DATE,
        total_amount REAL,
        paid_amount REAL,
        status TEXT
    )
''')

# Insert doctors
doctors = [
    ("Dr. Rajesh Kumar", "Cardiology", "Cardiology", "9876543210"),
    ("Dr. Priya Sharma", "Dermatology", "Dermatology", "9876543211"),
    ("Dr. Amit Patel", "Orthopedics", "Orthopedics", "9876543212"),
    ("Dr. Sneha Reddy", "General Medicine", "General Medicine", "9876543213"),
    ("Dr. Vikram Singh", "Pediatrics", "Pediatrics", "9876543214"),
    ("Dr. Neha Gupta", "Cardiology", "Cardiology", "9876543215"),
    ("Dr. Anil Desai", "Dermatology", "Dermatology", "9876543216"),
    ("Dr. Pooja Mehta", "Orthopedics", "Orthopedics", "9876543217"),
    ("Dr. Sanjay Verma", "General Medicine", "General Medicine", "9876543218"),
    ("Dr. Kavita Nair", "Pediatrics", "Pediatrics", "9876543219"),
    ("Dr. Rohan Joshi", "Cardiology", "Cardiology", "9876543220"),
    ("Dr. Meera Iyer", "Dermatology", "Dermatology", "9876543221"),
    ("Dr. Suresh Menon", "Orthopedics", "Orthopedics", "9876543222"),
    ("Dr. Anjali Kapoor", "General Medicine", "General Medicine", "9876543223"),
    ("Dr. Rahul Khanna", "Pediatrics", "Pediatrics", "9876543224"),
]

cursor.executemany(
    "INSERT INTO doctors (name, specialization, department, phone) VALUES (?, ?, ?, ?)",
    doctors
)

# Insert 200 patients
first_names = ["John", "Jane", "Michael", "Emily", "David", "Sarah", "James", "Maria", "Robert", "Lisa", "William", "Jennifer", "Richard", "Linda", "Charles"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Martinez", "Rodriguez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]
cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow"]
genders = ["M", "F"]

patients = []
for i in range(200):
    first_name = random.choice(first_names)
    last_name = random.choice(last_names)
    email = f"{first_name.lower()}.{last_name.lower()}{i}@email.com"
    phone = f"987654{random.randint(1000, 9999)}"
    dob = f"{random.randint(1960, 2005)}-{random.randint(1, 12)}-{random.randint(1, 28)}"
    gender = random.choice(genders)
    city = random.choice(cities)
    reg_date = f"202{random.randint(3, 6)}-{random.randint(1, 12)}-{random.randint(1, 28)}"
    patients.append((first_name, last_name, email, phone, dob, gender, city, reg_date))

cursor.executemany(
    "INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, gender, city, registered_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
    patients
)

# Get patient and doctor IDs
cursor.execute("SELECT id FROM patients")
patient_ids = [row[0] for row in cursor.fetchall()]

cursor.execute("SELECT id FROM doctors")
doctor_ids = [row[0] for row in cursor.fetchall()]

# Insert 500 appointments
statuses = ["Scheduled", "Completed", "Cancelled", "No-Show"]
appointments = []
for i in range(500):
    patient_id = random.choice(patient_ids)
    doctor_id = random.choice(doctor_ids)
    date = f"2024-{random.randint(1, 12)}-{random.randint(1, 28)} {random.randint(9, 17)}:{random.randint(0, 59)}:00"
    status = random.choice(statuses)
    notes = f"Appointment {i+1}"
    appointments.append((patient_id, doctor_id, date, status, notes))

cursor.executemany(
    "INSERT INTO appointments (patient_id, doctor_id, appointment_date, status, notes) VALUES (?, ?, ?, ?, ?)",
    appointments
)

# Insert 350 treatments
cursor.execute("SELECT id FROM appointments WHERE status = 'Completed'")
completed_appointment_ids = [row[0] for row in cursor.fetchall()]

treatment_names = ["ECG", "Blood Test", "X-Ray", "MRI", "CT Scan", "Ultrasound", "Physical Therapy", "Consultation", "Vaccination", "Surgery Consultation"]
treatments = []
for i in range(min(350, len(completed_appointment_ids))):
    appointment_id = random.choice(completed_appointment_ids)
    treatment_name = random.choice(treatment_names)
    cost = round(random.uniform(500, 5000), 2)
    duration = random.randint(15, 120)
    treatments.append((appointment_id, treatment_name, cost, duration))

cursor.executemany(
    "INSERT INTO treatments (appointment_id, treatment_name, cost, duration_minutes) VALUES (?, ?, ?, ?)",
    treatments
)

# Insert 300 invoices
invoice_statuses = ["Paid", "Pending", "Overdue"]
invoices = []
for i in range(300):
    patient_id = random.choice(patient_ids)
    date = f"2024-{random.randint(1, 12)}-{random.randint(1, 28)}"
    total = round(random.uniform(500, 10000), 2)
    status = random.choice(invoice_statuses)
    
    if status == "Paid":
        paid = total
    elif status == "Pending":
        paid = 0
    else:
        paid = round(random.uniform(0, total * 0.5), 2)
    
    invoices.append((patient_id, date, total, paid, status))

cursor.executemany(
    "INSERT INTO invoices (patient_id, invoice_date, total_amount, paid_amount, status) VALUES (?, ?, ?, ?, ?)",
    invoices
)

conn.commit()

# Get counts
cursor.execute("SELECT COUNT(*) FROM patients")
patient_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM doctors")
doctor_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM appointments")
appointment_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM treatments")
treatment_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM invoices")
invoice_count = cursor.fetchone()[0]

conn.close()

print("=" * 50)
print("✅ DATABASE CREATED SUCCESSFULLY!")
print("=" * 50)
print(f"📊 Statistics:")
print(f"   - {doctor_count} Doctors")
print(f"   - {patient_count} Patients")
print(f"   - {appointment_count} Appointments")
print(f"   - {treatment_count} Treatments")
print(f"   - {invoice_count} Invoices")
print("=" * 50)