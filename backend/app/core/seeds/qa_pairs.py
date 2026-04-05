QA_PAIRS = [
    {
        "question": "How many patients do we have?",
        "sql": "SELECT COUNT(*) as total_patients FROM patients"
    },
    {
        "question": "List all doctors and their specializations",
        "sql": "SELECT name, specialization FROM doctors"
    },
    {
        "question": "Which doctor has the most appointments?",
        "sql": "SELECT d.name, COUNT(a.id) as appointment_count FROM doctors d JOIN appointments a ON d.id = a.doctor_id GROUP BY d.id ORDER BY appointment_count DESC LIMIT 1"
    },
    {
        "question": "What is the total revenue?",
        "sql": "SELECT SUM(total_amount) as total_revenue FROM invoices WHERE status = 'Paid'"
    },
    {
        "question": "Show revenue by doctor",
        "sql": "SELECT d.name, SUM(i.total_amount) as total_revenue FROM invoices i JOIN appointments a ON a.patient_id = i.patient_id JOIN doctors d ON d.id = a.doctor_id WHERE i.status = 'Paid' GROUP BY d.name ORDER BY total_revenue DESC"
    },
    {
        "question": "How many cancelled appointments last month?",
        "sql": "SELECT COUNT(*) as cancelled_count FROM appointments WHERE status = 'Cancelled' AND strftime('%Y-%m', appointment_date) = strftime('%Y-%m', date('now', '-1 month'))"
    },
    {
        "question": "Top 5 patients by spending",
        "sql": "SELECT p.first_name, p.last_name, SUM(i.total_amount) as total_spending FROM patients p JOIN invoices i ON p.id = i.patient_id WHERE i.status = 'Paid' GROUP BY p.id ORDER BY total_spending DESC LIMIT 5"
    },
    {
        "question": "Average treatment cost by specialization",
        "sql": "SELECT d.specialization, AVG(t.cost) as avg_cost FROM treatments t JOIN appointments a ON t.appointment_id = a.id JOIN doctors d ON a.doctor_id = d.id GROUP BY d.specialization"
    },
    {
        "question": "Which city has the most patients?",
        "sql": "SELECT city, COUNT(*) as patient_count FROM patients GROUP BY city ORDER BY patient_count DESC LIMIT 1"
    },
    {
        "question": "List patients who visited more than 3 times",
        "sql": "SELECT p.first_name, p.last_name, COUNT(a.id) as visit_count FROM patients p JOIN appointments a ON p.id = a.patient_id GROUP BY p.id HAVING visit_count > 3"
    },
    {
        "question": "Show unpaid invoices",
        "sql": "SELECT p.first_name, p.last_name, i.total_amount, i.invoice_date FROM invoices i JOIN patients p ON i.patient_id = p.id WHERE i.status IN ('Pending', 'Overdue')"
    },
    {
        "question": "What percentage of appointments are no-shows?",
        "sql": "SELECT ROUND(100.0 * SUM(CASE WHEN status = 'No-Show' THEN 1 ELSE 0 END) / COUNT(*), 2) as no_show_percentage FROM appointments"
    },
    {
        "question": "Show monthly appointment count for the past 6 months",
        "sql": "SELECT strftime('%Y-%m', appointment_date) as month, COUNT(*) as appointment_count FROM appointments WHERE appointment_date >= date('now', '-6 months') GROUP BY month ORDER BY month DESC"
    },
    {
        "question": "Revenue trend by month",
        "sql": "SELECT strftime('%Y-%m', invoice_date) as month, SUM(total_amount) as revenue FROM invoices WHERE status = 'Paid' AND invoice_date >= date('now', '-6 months') GROUP BY month ORDER BY month DESC"
    },
    {
        "question": "List patients with overdue invoices",
        "sql": "SELECT DISTINCT p.first_name, p.last_name, i.total_amount, i.invoice_date FROM invoices i JOIN patients p ON i.patient_id = p.id WHERE i.status = 'Overdue'"
    }
]

def get_qa_pairs():
    return QA_PAIRS