-- =====================================================
-- Migration: 001_create_patients.sql
-- Description: Create patients table
-- =====================================================

CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    date_of_birth DATE,
    gender TEXT CHECK(gender IN ('M', 'F')),
    city TEXT,
    registered_date DATE
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_patients_city ON patients(city);
CREATE INDEX IF NOT EXISTS idx_patients_gender ON patients(gender);
CREATE INDEX IF NOT EXISTS idx_patients_registered_date ON patients(registered_date);

-- Add comments for documentation
COMMENT ON TABLE patients IS 'Stores patient demographic information';
COMMENT ON COLUMN patients.id IS 'Unique identifier for each patient';
COMMENT ON COLUMN patients.first_name IS 'Patient first name';
COMMENT ON COLUMN patients.last_name IS 'Patient last name';
COMMENT ON COLUMN patients.email IS 'Patient email address (optional)';
COMMENT ON COLUMN patients.phone IS 'Patient contact number (optional)';
COMMENT ON COLUMN patients.date_of_birth IS 'Patient date of birth';
COMMENT ON COLUMN patients.gender IS 'Patient gender - M or F';
COMMENT ON COLUMN patients.city IS 'City where patient resides';
COMMENT ON COLUMN patients.registered_date IS 'Date when patient registered in system';

-- Verify table creation
SELECT '✅ patients table created successfully' as status;
SELECT COUNT(*) as table_exists FROM sqlite_master WHERE type='table' AND name='patients';