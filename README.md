# Flight Booking System

A simple Python flight booking, lookup, and cancellation application backed by MySQL and a Tkinter GUI for booking and cancellation.

## Prerequisites

- **Python 3.x** (with `tkinter` included)
- **MySQL Server** installed and running locally (`localhost`)
- **`mysql-connector-python`** package

## 1. Import `schema.sql`

Create the `flight` database, required tables (`bookings` and `flights`), and sample flight records using `schema.sql`:

- **Using MySQL Command Line / Terminal:**
  ```bash
  mysql -u root -p < schema.sql