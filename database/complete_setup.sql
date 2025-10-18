-- Healthcare Appointment Management System Database Setup
-- Run this script in MySQL Workbench to create the database and tables

-- Create database
DROP DATABASE IF EXISTS healthcare_db;
CREATE DATABASE healthcare_db;
USE healthcare_db;

-- Create patients table
CREATE TABLE patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create appointments table
CREATE TABLE appointment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time TIME NOT NULL,
    status VARCHAR(20) DEFAULT 'scheduled',
    queue_position INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patient(id) ON DELETE CASCADE
);

-- Insert sample patients
INSERT INTO patient (name, email, phone) VALUES
('John Doe', 'john@example.com', '1234567890'),
('Jane Smith', 'jane@example.com', '0987654321'),
('Bob Johnson', 'bob@example.com', '1122334455'),
('Alice Brown', 'alice@example.com', '5566778899'),
('Charlie Wilson', 'charlie@example.com', '9988776655');

-- Insert sample appointments for today
INSERT INTO appointment (patient_id, appointment_date, appointment_time, status, queue_position) VALUES
(1, CURDATE(), '09:00:00', 'scheduled', 1),
(2, CURDATE(), '10:00:00', 'scheduled', 2),
(3, CURDATE(), '11:00:00', 'scheduled', 3),
(4, CURDATE(), '14:00:00', 'scheduled', 4),
(5, CURDATE(), '15:00:00', 'scheduled', 5);

-- Insert sample appointments for tomorrow
INSERT INTO appointment (patient_id, appointment_date, appointment_time, status, queue_position) VALUES
(1, DATE_ADD(CURDATE(), INTERVAL 1 DAY), '09:30:00', 'scheduled', 1),
(2, DATE_ADD(CURDATE(), INTERVAL 1 DAY), '10:30:00', 'scheduled', 2),
(3, DATE_ADD(CURDATE(), INTERVAL 1 DAY), '11:30:00', 'scheduled', 3);

-- Create indexes for better performance
CREATE INDEX idx_appointment_date ON appointment(appointment_date);
CREATE INDEX idx_appointment_status ON appointment(status);
CREATE INDEX idx_patient_email ON patient(email);

-- Verify the setup
SELECT 'Database setup completed successfully!' as status;
SELECT COUNT(*) as total_patients FROM patient;
SELECT COUNT(*) as total_appointments FROM appointment;
SELECT COUNT(*) as today_appointments FROM appointment WHERE appointment_date = CURDATE();
