-- =====================================================
-- Migration: 002_create_doctors.sql
-- Description: Create doctors table
-- =====================================================

CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT,
    department TEXT,
    phone TEXT
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_doctors_specialization ON doctors(specialization);
CREATE INDEX IF NOT EXISTS idx_doctors_department ON doctors(department);

-- Add comments
COMMENT ON TABLE doctors IS 'Stores doctor information';
COMMENT ON COLUMN doctors.id IS 'Unique identifier for each doctor';
COMMENT ON COLUMN doctors.name IS 'Doctor full name';
COMMENT ON COLUMN doctors.specialization IS 'Medical specialization (Cardiology, Dermatology, etc.)';
COMMENT ON COLUMN doctors.department IS 'Department where doctor works';
COMMENT ON COLUMN doctors.phone IS 'Doctor contact number';

-- Insert default specializations reference (for documentation)
-- Available specializations: Cardiology, Dermatology, Orthopedics, General Medicine, Pediatrics

-- Verify table creation
SELECT '✅ doctors table created successfully' as status;
SELECT COUNT(*) as table_exists FROM sqlite_master WHERE type='table' AND name='doctors';