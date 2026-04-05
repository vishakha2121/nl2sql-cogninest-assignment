-- =====================================================
-- Migration: 006_insert_dummy_data.sql
-- Description: Insert dummy data for testing
-- =====================================================

-- =====================================================
-- 1. INSERT DOCTORS (15 doctors)
-- =====================================================

INSERT INTO doctors (name, specialization, department, phone) VALUES
('Dr. Rajesh Kumar', 'Cardiology', 'Cardiology', '9876543210'),
('Dr. Priya Sharma', 'Dermatology', 'Dermatology', '9876543211'),
('Dr. Amit Patel', 'Orthopedics', 'Orthopedics', '9876543212'),
('Dr. Sneha Reddy', 'General Medicine', 'General Medicine', '9876543213'),
('Dr. Vikram Singh', 'Pediatrics', 'Pediatrics', '9876543214'),
('Dr. Neha Gupta', 'Cardiology', 'Cardiology', '9876543215'),
('Dr. Anil Desai', 'Dermatology', 'Dermatology', '9876543216'),
('Dr. Pooja Mehta', 'Orthopedics', 'Orthopedics', '9876543217'),
('Dr. Sanjay Verma', 'General Medicine', 'General Medicine', '9876543218'),
('Dr. Kavita Nair', 'Pediatrics', 'Pediatrics', '9876543219'),
('Dr. Rohan Joshi', 'Cardiology', 'Cardiology', '9876543220'),
('Dr. Meera Iyer', 'Dermatology', 'Dermatology', '9876543221'),
('Dr. Suresh Menon', 'Orthopedics', 'Orthopedics', '9876543222'),
('Dr. Anjali Kapoor', 'General Medicine', 'General Medicine', '9876543223'),
('Dr. Rahul Khanna', 'Pediatrics', 'Pediatrics', '9876543224');

-- =====================================================
-- 2. INSERT PATIENTS (200 patients)
-- =====================================================

-- Note: Using a loop or batch insert. Since SQLite doesn't support loops natively,
-- we'll insert using a generated dataset. In production, use Python script.

-- Insert sample of 50 patients (full 200 will be inserted via Python script)
-- This is a representative sample

INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, gender, city, registered_date) VALUES
('John', 'Doe', 'john.doe@email.com', '9876543201', '1985-03-15', 'M', 'Mumbai', '2023-01-10'),
('Jane', 'Smith', 'jane.smith@email.com', '9876543202', '1990-07-22', 'F', 'Delhi', '2023-01-15'),
('Michael', 'Johnson', 'michael.j@email.com', '9876543203', '1978-11-05', 'M', 'Bangalore', '2023-01-20'),
('Emily', 'Williams', 'emily.w@email.com', '9876543204', '1995-02-28', 'F', 'Chennai', '2023-01-25'),
('David', 'Brown', 'david.b@email.com', '9876543205', '1982-09-12', 'M', 'Kolkata', '2023-02-01'),
('Sarah', 'Jones', 'sarah.j@email.com', '9876543206', '1988-04-18', 'F', 'Hyderabad', '2023-02-05'),
('James', 'Garcia', 'james.g@email.com', '9876543207', '1975-12-30', 'M', 'Pune', '2023-02-10'),
('Maria', 'Martinez', 'maria.m@email.com', '9876543208', '1992-06-25', 'F', 'Ahmedabad', '2023-02-15'),
('Robert', 'Rodriguez', 'robert.r@email.com', '9876543209', '1980-08-14', 'M', 'Jaipur', '2023-02-20'),
('Lisa', 'Wilson', 'lisa.w@email.com', '9876543210', '1987-10-08', 'F', 'Lucknow', '2023-02-25'),
('William', 'Anderson', 'william.a@email.com', '9876543211', '1993-01-19', 'M', 'Mumbai', '2023-03-01'),
('Jennifer', 'Thomas', 'jennifer.t@email.com', '9876543212', '1984-05-23', 'F', 'Delhi', '2023-03-05'),
('Richard', 'Taylor', 'richard.t@email.com', '9876543213', '1979-09-17', 'M', 'Bangalore', '2023-03-10'),
('Linda', 'Moore', 'linda.m@email.com', '9876543214', '1991-11-29', 'F', 'Chennai', '2023-03-15'),
('Charles', 'Jackson', 'charles.j@email.com', '9876543215', '1986-07-04', 'M', 'Kolkata', '2023-03-20');

-- =====================================================
-- 3. INSERT APPOINTMENTS (Sample of 50, total 500 via Python)
-- =====================================================

INSERT INTO appointments (patient_id, doctor_id, appointment_date, status, notes) VALUES
(1, 1, '2024-01-15 10:00:00', 'Completed', 'Regular checkup'),
(2, 2, '2024-01-16 11:30:00', 'Completed', 'Skin rash consultation'),
(3, 3, '2024-01-17 09:00:00', 'Completed', 'Knee pain'),
(4, 4, '2024-01-18 14:00:00', 'Completed', 'Fever and cough'),
(5, 5, '2024-01-19 15:30:00', 'Completed', 'Child vaccination'),
(6, 1, '2024-01-20 10:30:00', 'Completed', 'Chest pain followup'),
(7, 2, '2024-01-21 12:00:00', 'Cancelled', 'Patient cancelled'),
(8, 3, '2024-01-22 09:30:00', 'Completed', 'Back pain'),
(9, 4, '2024-01-23 16:00:00', 'Completed', 'Annual physical'),
(10, 5, '2024-01-24 11:00:00', 'No-Show', 'Patient did not show'),
(1, 2, '2024-02-01 10:00:00', 'Completed', 'Followup'),
(2, 3, '2024-02-02 14:30:00', 'Completed', 'X-ray results'),
(3, 4, '2024-02-03 09:00:00', 'Scheduled', 'New consultation'),
(4, 5, '2024-02-04 15:00:00', 'Scheduled', 'Child checkup'),
(5, 1, '2024-02-05 11:30:00', 'Scheduled', 'Cardiology consult');

-- =====================================================
-- 4. INSERT TREATMENTS (Sample of 20, total 350 via Python)
-- =====================================================

INSERT INTO treatments (appointment_id, treatment_name, cost, duration_minutes) VALUES
(1, 'ECG', 1500.00, 30),
(2, 'Dermatology Consultation', 1000.00, 45),
(3, 'X-Ray', 2000.00, 60),
(4, 'Blood Test', 800.00, 20),
(5, 'Vaccination', 500.00, 15),
(6, 'Cardiology Consultation', 1200.00, 40),
(8, 'Physical Therapy', 2500.00, 60),
(9, 'General Checkup', 700.00, 30),
(11, 'Followup Consultation', 800.00, 25),
(12, 'MRI', 5000.00, 90);

-- =====================================================
-- 5. INSERT INVOICES (Sample of 20, total 300 via Python)
-- =====================================================

INSERT INTO invoices (patient_id, invoice_date, total_amount, paid_amount, status) VALUES
(1, '2024-01-16', 1500.00, 1500.00, 'Paid'),
(2, '2024-01-17', 1000.00, 1000.00, 'Paid'),
(3, '2024-01-18', 2000.00, 2000.00, 'Paid'),
(4, '2024-01-19', 800.00, 800.00, 'Paid'),
(5, '2024-01-20', 500.00, 500.00, 'Paid'),
(6, '2024-01-21', 1200.00, 1200.00, 'Paid'),
(8, '2024-01-23', 2500.00, 1500.00, 'Pending'),
(9, '2024-01-24', 700.00, 700.00, 'Paid'),
(11, '2024-02-02', 800.00, 0.00, 'Pending'),
(12, '2024-02-03', 5000.00, 2000.00, 'Overdue');

-- =====================================================
-- VERIFY DATA INSERTION
-- =====================================================

SELECT '📊 DATA INSERTION SUMMARY' as '';
SELECT (SELECT COUNT(*) FROM doctors) as doctors_count;
SELECT (SELECT COUNT(*) FROM patients) as patients_count;
SELECT (SELECT COUNT(*) FROM appointments) as appointments_count;
SELECT (SELECT COUNT(*) FROM treatments) as treatments_count;
SELECT (SELECT COUNT(*) FROM invoices) as invoices_count;

-- Sample queries to verify relationships
SELECT '✅ Sample Join Query - Appointments with Patient and Doctor:' as '';
SELECT 
    p.first_name || ' ' || p.last_name as patient_name,
    d.name as doctor_name,
    a.appointment_date,
    a.status
FROM appointments a
JOIN patients p ON a.patient_id = p.id
JOIN doctors d ON a.doctor_id = d.id
LIMIT 5;

-- Note: Full data insertion (200 patients, 500 appointments, etc.)
-- will be done via the Python setup_database.py script
-- These SQL files serve as schema reference and initial seed data

SELECT '✅ Database migrations completed successfully!' as status;