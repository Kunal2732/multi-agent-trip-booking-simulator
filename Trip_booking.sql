SELECT VERSION();

CREATE DATABASE travel_booking;

USE travel_booking;

-- FLIGHTS TABLE
CREATE TABLE flights (
    flight_id INT AUTO_INCREMENT PRIMARY KEY,
    airline VARCHAR(100) NOT NULL,
    flight_number VARCHAR(30) NOT NULL,
    source_city VARCHAR(100) NOT NULL,
    destination_city VARCHAR(100) NOT NULL,
    departure_time DATETIME NOT NULL,
    arrival_time DATETIME NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    available_seats INT DEFAULT 0
);

-- FLIGHT BOOKINGS TABLE
CREATE TABLE flight_bookings (
    flight_booking_id INT AUTO_INCREMENT PRIMARY KEY,
    flight_id INT NOT NULL,
    passenger_name VARCHAR(100) NOT NULL,
    booking_status VARCHAR(30) DEFAULT 'Confirmed',
    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (flight_id) REFERENCES flights(flight_id)
);

-- TOURIST ATTRACTIONS TABLE
CREATE TABLE attractions (
    attraction_id INT AUTO_INCREMENT PRIMARY KEY,
    attraction_name VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL,
    description TEXT,
    entry_fee DECIMAL(10,2) DEFAULT 0,
    duration_hours DECIMAL(4,1),
    available_tickets INT DEFAULT 0
);

-- ATTRACTION BOOKINGS TABLE
CREATE TABLE attraction_bookings (
    attraction_booking_id INT AUTO_INCREMENT PRIMARY KEY,
    attraction_id INT NOT NULL,
    visitor_name VARCHAR(100) NOT NULL,
    visit_date DATE NOT NULL,
    tickets INT DEFAULT 1,
    total_cost DECIMAL(10,2) NOT NULL,
    booking_status VARCHAR(30) DEFAULT 'Confirmed',
    FOREIGN KEY (attraction_id) REFERENCES attractions(attraction_id)
);


CREATE TABLE destinations (
    destination_id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    description TEXT
);

CREATE TABLE hotels (
    hotel_id INT AUTO_INCREMENT PRIMARY KEY,
    hotel_name VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL,
    price_per_night DECIMAL(10,2) NOT NULL,
    rating DECIMAL(2,1),
    available_rooms INT DEFAULT 0
);

CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    destination VARCHAR(100) NOT NULL,
    hotel_name VARCHAR(150),
    check_in DATE,
    check_out DATE,
    total_cost DECIMAL(10,2),
    booking_status VARCHAR(30) DEFAULT 'Pending'
);

SHOW TABLES;

-- INSERT SAMPLE FLIGHTS
INSERT INTO flights
(airline, flight_number, source_city, destination_city,
 departure_time, arrival_time, price, available_seats)
VALUES
('IndiGo', '6E-201', 'Delhi', 'Jaipur',
 '2026-11-25 08:00:00', '2026-11-25 09:00:00', 3500, 45),

('Air India', 'AI-401', 'Delhi', 'Jaipur',
 '2026-11-25 11:00:00', '2026-11-25 12:10:00', 4200, 30),

('IndiGo', '6E-305', 'Delhi', 'Goa',
 '2026-11-25 06:30:00', '2026-11-25 09:00:00', 5500, 40),

('Air India', 'AI-502', 'Delhi', 'Goa',
 '2026-11-25 14:00:00', '2026-11-25 16:30:00', 6200, 25),

('IndiGo', '6E-410', 'Delhi', 'Mumbai',
 '2026-11-25 09:00:00', '2026-11-25 11:10:00', 4800, 35),

('Air India', 'AI-601', 'Delhi', 'Manali',
 '2026-11-25 07:00:00', '2026-11-25 08:30:00', 3900, 20);


-- INSERT TOURIST ATTRACTIONS
INSERT INTO attractions
(attraction_name, city, description, entry_fee,
 duration_hours, available_tickets)
VALUES
('Hawa Mahal', 'Jaipur',
 'Historic palace known for its beautiful windows',
 100, 2, 100),

('Amber Fort', 'Jaipur',
 'Historic hilltop fort and palace',
 200, 3, 80),

('City Palace', 'Jaipur',
 'Royal palace complex and museum',
 150, 2, 70),

('Baga Beach', 'Goa',
 'Popular beach with water activities',
 0, 3, 200),

('Dudhsagar Falls', 'Goa',
 'Famous waterfall surrounded by greenery',
 400, 4, 50),

('Basilica of Bom Jesus', 'Goa',
 'Historic church and UNESCO World Heritage Site',
 0, 1, 100),

('Hadimba Temple', 'Manali',
 'Ancient wooden temple surrounded by cedar forest',
 0, 1, 100),

('Solang Valley', 'Manali',
 'Mountain destination known for adventure activities',
 500, 4, 60),

('Mall Road', 'Manali',
 'Popular shopping and walking area',
 0, 2, 150),

('Gateway of India', 'Mumbai',
 'Famous waterfront monument',
 0, 1, 200),

('Marine Drive', 'Mumbai',
 'Scenic coastal promenade',
 0, 2, 150);
 
-- Add destinations
INSERT INTO destinations (city, country, description)
VALUES
('Jaipur', 'India', 'The Pink City, famous for forts and palaces'),
('Goa', 'India', 'Popular beach destination'),
('Manali', 'India', 'Mountain destination in Himachal Pradesh'),
('Mumbai', 'India', 'Major metropolitan city');

-- Add hotels
INSERT INTO hotels
(hotel_name, city, price_per_night, rating, available_rooms)
VALUES
('Royal Palace Hotel', 'Jaipur', 2500, 4.5, 10),
('Pink City Residency', 'Jaipur', 1800, 4.0, 8),
('Jaipur Grand Resort', 'Jaipur', 3500, 4.8, 5),

('Beach View Resort', 'Goa', 4000, 4.6, 12),
('Ocean Paradise Hotel', 'Goa', 3000, 4.2, 7),
('Sunset Beach Inn', 'Goa', 2200, 3.9, 9),

('Mountain View Hotel', 'Manali', 2800, 4.5, 10),
('Snow Valley Resort', 'Manali', 3500, 4.7, 6),
('Hilltop Residency', 'Manali', 1900, 4.0, 8),

('City Comfort Hotel', 'Mumbai', 3200, 4.3, 10),
('Grand Mumbai Stay', 'Mumbai', 4500, 4.8, 4);

SELECT * FROM flights;

SELECT * FROM attractions;

SELECT destination_city, COUNT(*) AS total_flights
FROM flights
GROUP BY destination_city;

ALTER TABLE bookings
ADD COLUMN guest_count INT NOT NULL DEFAULT 1,
ADD COLUMN rooms_booked INT NOT NULL DEFAULT 1,
ADD COLUMN guest_names TEXT;

SELECT *
FROM hotels
WHERE city = 'Jaipur'
ORDER BY price_per_night ASC;

SELECT * FROM bookings;

SELECT hotel_name, available_rooms
FROM hotels
WHERE hotel_name = 'Pink City Residency';


SELECT * FROM bookings
ORDER BY booking_id DESC;

SELECT hotel_name, available_rooms
FROM hotels
WHERE hotel_name = 'Grand Mumbai Stay';

SELECT *
FROM bookings
ORDER BY booking_id DESC
LIMIT 5;

SELECT hotel_name, available_rooms
FROM hotels
WHERE hotel_name = 'Jaipur Grand Resort';