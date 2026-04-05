-- =====================================================
-- Migration: 004_create_treatments.sql
-- Description: Create treatments table
-- =====================================================

CREATE TABLE IF NOT EXISTS treatments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    appointment_id INTEGER NOT NULL,
    treatment_name TEXT NOT NULL,
    cost REAL DEFAULT 0 CHECK(cost >= 0),
    duration_minutes INTEGER DEFAULT 0 CHECK(duration_minutes >= 0),
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_treatments_appointment_id ON treatments(appointment_id);
CREATE INDEX IF NOT EXISTS idx_treatments_name ON treatments(treatment_name);

-- Add comments
COMMENT ON TABLE treatments IS 'Stores treatments/procedures performed during appointments';
COMMENT ON COLUMN treatments.id IS 'Unique identifier for each treatment';
COMMENT ON COLUMN treatments.appointment_id IS 'Foreign key referencing appointments table';
COMMENT ON COLUMN treatments.treatment_name IS 'Name of the treatment or procedure';
COMMENT ON COLUMN treatments.cost IS 'Cost of the treatment in INR';
COMMENT ON COLUMN treatments.duration_minutes IS 'Duration of treatment in minutes';

-- Verify table creation
SELECT '✅ treatments table created successfully' as status;
SELECT COUNT(*) as table_exists FROM sqlite_master WHERE type='table' AND name='treatments';