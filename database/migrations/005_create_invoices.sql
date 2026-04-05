-- =====================================================
-- Migration: 005_create_invoices.sql
-- Description: Create invoices table
-- =====================================================

CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    invoice_date DATE NOT NULL,
    total_amount REAL NOT NULL CHECK(total_amount >= 0),
    paid_amount REAL DEFAULT 0 CHECK(paid_amount >= 0),
    status TEXT DEFAULT 'Pending' CHECK(status IN ('Paid', 'Pending', 'Overdue')),
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_invoices_patient_id ON invoices(patient_id);
CREATE INDEX IF NOT EXISTS idx_invoices_date ON invoices(invoice_date);
CREATE INDEX IF NOT EXISTS idx_invoices_status ON invoices(status);

-- Create composite indexes
CREATE INDEX IF NOT EXISTS idx_invoices_patient_status ON invoices(patient_id, status);
CREATE INDEX IF NOT EXISTS idx_invoices_date_status ON invoices(invoice_date, status);

-- Add comments
COMMENT ON TABLE invoices IS 'Stores invoice/billing information for patients';
COMMENT ON COLUMN invoices.id IS 'Unique identifier for each invoice';
COMMENT ON COLUMN invoices.patient_id IS 'Foreign key referencing patients table';
COMMENT ON COLUMN invoices.invoice_date IS 'Date when invoice was created';
COMMENT ON COLUMN invoices.total_amount IS 'Total amount billed';
COMMENT ON COLUMN invoices.paid_amount IS 'Amount paid by patient';
COMMENT ON COLUMN invoices.status IS 'Payment status: Paid, Pending, Overdue';

-- Create trigger to auto-calculate remaining amount (optional)
-- This trigger is commented as SQLite doesn't support computed columns
/*
CREATE TRIGGER IF NOT EXISTS update_invoice_status 
AFTER UPDATE OF paid_amount ON invoices
BEGIN
    UPDATE invoices 
    SET status = CASE 
        WHEN NEW.paid_amount >= NEW.total_amount THEN 'Paid'
        WHEN NEW.paid_amount > 0 AND NEW.paid_amount < NEW.total_amount THEN 'Pending'
        WHEN NEW.paid_amount = 0 AND julianday('now') > julianday(NEW.invoice_date) + 30 THEN 'Overdue'
        ELSE 'Pending'
    END
    WHERE id = NEW.id;
END;
*/

-- Verify table creation
SELECT '✅ invoices table created successfully' as status;
SELECT COUNT(*) as table_exists FROM sqlite_master WHERE type='table' AND name='invoices';