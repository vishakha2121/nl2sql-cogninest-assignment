-- =====================================================
-- Migration: 003_create_appointments.sql
-- Description: Create appointments table with foreign keys
-- =====================================================

CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    doctor_id INTEGER NOT NULL,
    appointment_date DATETIME NOT NULL,
    status TEXT DEFAULT 'Scheduled' CHECK(status IN ('Scheduled', 'Completed', 'Cancelled', 'No-Show')),
    notes TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_appointments_patient_id ON appointments(patient_id);
CREATE INDEX IF NOT EXISTS idx_appointments_doctor_id ON appointments(doctor_id);
CREATE INDEX IF NOT EXISTS idx_appointments_date ON appointments(appointment_date);
CREATE INDEX IF NOT EXISTS idx_appointments_status ON appointments(status);

-- Create composite index for common queries
CREATE INDEX IF NOT EXISTS idx_appointments_doctor_date ON appointments(doctor_id, appointment_date);
CREATE INDEX IF NOT EXISTS idx_appointments_patient_status ON appointments(patient_id, status);

-- Add comments
COMMENT ON TABLE appointments IS 'Stores appointment records between patients and doctors';
COMMENT ON COLUMN appointments.id IS 'Unique identifier for each appointment';
COMMENT ON COLUMN appointments.patient_id IS 'Foreign key referencing patients table';
COMMENT ON COLUMN appointments.doctor_id IS 'Foreign key referencing doctors table';
COMMENT ON COLUMN appointments.appointment_date IS 'Date and time of appointment';
COMMENT ON COLUMN appointments.status IS 'Current status: Scheduled, Completed, Cancelled, No-Show';
COMMENT ON COLUMN appointments.notes IS 'Optional notes about the appointment';

-- Verify foreign key constraints
PRAGMA foreign_key_check;

-- Verify table creation
SELECT '✅ appointments table created successfully' as status;
SELECT COUNT(*) as table_exists FROM sqlite_master WHERE type='table' AND name='appointments';