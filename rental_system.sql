-- -------------------------------
-- DATABASE
-- -------------------------------
DROP DATABASE IF EXISTS rental_system;
CREATE DATABASE rental_system;
USE rental_system;

-- -------------------------------
-- USERS TABLE
-- -------------------------------
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    contact VARCHAR(20) UNIQUE,
    password VARCHAR(255) NOT NULL,
    id_verification VARCHAR(100),
    address VARCHAR(255)
);

-- -------------------------------
-- VEHICLES TABLE
-- -------------------------------
CREATE TABLE vehicles (
    vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
    type ENUM('Car','Bike') NOT NULL,
    name VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    color VARCHAR(30),
    registration_number VARCHAR(50) UNIQUE NOT NULL,
    price_per_day DECIMAL(10,2) NOT NULL,
    location VARCHAR(50),
    status ENUM('available','booked') DEFAULT 'available'
);

-- -------------------------------
-- BOOKINGS TABLE
-- -------------------------------
CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    user_id INT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    payment_mode VARCHAR(20) NOT NULL,
    booking_status ENUM('booked','completed','cancelled') DEFAULT 'booked',
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- -------------------------------
-- INSERT VEHICLES (10 Cars + 10 Bikes)
-- -------------------------------

-- Cars
INSERT INTO vehicles (type, name, model, color, registration_number, price_per_day, location)
VALUES
('Car','Honda Civic','2022','White','CAR001',2000,'Delhi'),
('Car','Toyota Corolla','2021','Black','CAR002',1800,'Delhi'),
('Car','Hyundai Creta','2023','Silver','CAR003',2500,'Mumbai'),
('Car','Kia Seltos','2022','Red','CAR004',2200,'Mumbai'),
('Car','Mahindra XUV500','2023','Blue','CAR005',3000,'Bangalore'),
('Car','Tata Harrier','2022','White','CAR006',2800,'Bangalore'),
('Car','Maruti Swift','2023','Grey','CAR007',1500,'Chennai'),
('Car','Honda City','2022','Black','CAR008',2000,'Chennai'),
('Car','Ford EcoSport','2021','Blue','CAR009',2100,'Delhi'),
('Car','Toyota Fortuner','2023','White','CAR010',4000,'Mumbai');

-- Bikes
INSERT INTO vehicles (type, name, model, color, registration_number, price_per_day, location)
VALUES
('Bike','Royal Enfield Classic','2022','Black','BIKE001',500,'Delhi'),
('Bike','Honda CB Shine','2021','Red','BIKE002',300,'Delhi'),
('Bike','Bajaj Pulsar','2023','Blue','BIKE003',350,'Mumbai'),
('Bike','TVS Apache','2022','Black','BIKE004',400,'Mumbai'),
('Bike','KTM Duke','2023','Orange','BIKE005',450,'Bangalore'),
('Bike','Hero Splendor','2022','Red','BIKE006',250,'Bangalore'),
('Bike','Yamaha FZ','2023','Grey','BIKE007',400,'Chennai'),
('Bike','Honda Hornet','2022','Black','BIKE008',450,'Chennai'),
('Bike','KTM RC','2023','Orange','BIKE009',500,'Delhi'),
('Bike','Suzuki Gixxer','2022','Blue','BIKE010',400,'Mumbai');


SELECT b.booking_id, u.name, v.name AS vehicle_name, b.start_date, b.end_date, b.total_price, b.booking_status
FROM bookings b
JOIN users u ON b.user_id = u.user_id
JOIN vehicles v ON b.vehicle_id = v.vehicle_id;

select * from bookings;