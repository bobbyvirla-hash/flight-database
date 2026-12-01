CREATE DATABASE flight;
USE flight;

CREATE TABLE bookings (
    PassengerID INT NOT NULL PRIMARY KEY,
    PassengerName VARCHAR(100),
    SeatNumber VARCHAR(10),
    TravelDate DATE,
    ArrivalDate DATE,
    ContactNumber VARCHAR(20),
    Email VARCHAR(100),
    Class VARCHAR(20)
);

CREATE TABLE flights (
    FNO VARCHAR(10) NOT NULL PRIMARY KEY,
    Origin VARCHAR(50),
    Destination VARCHAR(50),
    DepartureTime VARCHAR(20),
    ArrivalTime VARCHAR(20)
);

INSERT INTO flights VALUES ('AF229', 'Paris', 'New York', '10:30', '13:15');
INSERT INTO flights VALUES ('AF871', 'Paris', 'Toronto', '13:40', '16:10');
INSERT INTO flights VALUES ('AI117', 'Delhi', 'Amritsar', '07:00', '08:15');
INSERT INTO flights VALUES ('AI208', 'Kathmandu', 'Delhi', '14:20', '16:05');
INSERT INTO flights VALUES ('BA304', 'London', 'Paris', '08:15', '10:30');
INSERT INTO flights VALUES ('BA911', 'London', 'Berlin', '11:00', '14:05');
INSERT INTO flights VALUES ('CX712', 'Hong Kong', 'Bangkok', '09:10', '11:15');
INSERT INTO flights VALUES ('CX831', 'Hong Kong', 'New York', '16:45', '20:30');
INSERT INTO flights VALUES ('EK378', 'Dubai', 'Bangkok', '03:15', '12:25');
INSERT INTO flights VALUES ('EK521', 'Dubai', 'Hyderabad', '22:10', '03:20');
INSERT INTO flights VALUES ('IND105', 'Mumbai', 'Bengaluru', '06:30', '08:05');
INSERT INTO flights VALUES ('IND302', 'Chennai', 'Kolkata', '15:00', '17:20');
INSERT INTO flights VALUES ('LH644', 'Frankfurt', 'Dubai', '13:30', '22:15');
INSERT INTO flights VALUES ('LH759', 'Frankfurt', 'Chennai', '11:45', '00:50');
INSERT INTO flights VALUES ('QR119', 'Doha', 'Rome', '08:25', '13:10');
INSERT INTO flights VALUES ('QR237', 'Doha', 'Istanbul', '07:50', '12:15');
INSERT INTO flights VALUES ('SG407', 'Delhi', 'Goa', '12:10', '14:45');
INSERT INTO flights VALUES ('SG918', 'Mumbai', 'Jaipur', '18:30', '20:10');
INSERT INTO flights VALUES ('UA739', 'Chicago', 'San Francisco', '09:00', '11:30');
INSERT INTO flights VALUES ('UA854', 'San Francisco', 'Shanghai', '13:15', '18:00');