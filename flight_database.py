import tkinter as tk
from tkinter import messagebox
import mysql.connector as sqlcon
import random

def connect_db():
    return sqlcon.connect(host='localhost', user='root', password='tiger', database='flight')

def flight_booking():
    con = connect_db()
    cur = con.cursor()

    def generate_pid():
        while True:
            k = random.randint(1000, 10000)
            cur.execute('SELECT COUNT(*) FROM bookings WHERE PassengerID = {}'.format(k))
            if cur.fetchone()[0] == 0:
                return k

    def submit_booking():
        pid = generate_pid()
        pname = entry_name.get()
        sno = entry_seat.get()
        tdate = entry_tdate.get()
        adate = entry_adate.get()
        cno = entry_cno.get()
        ename = entry_email.get()
        clss = entry_class.get()
        q = 'INSERT INTO bookings VALUES ({}, "{}", "{}", "{}", "{}", "{}", "{}", "{}")'.format(
            pid, pname, sno, tdate, adate, cno, ename, clss
        )
        cur.execute(q)
        con.commit()
        messagebox.showinfo("Booking Confirmed", f"Your Passenger ID is: {pid}")

    root = tk.Tk()
    root.title("Flight Booking System")

    tk.Label(root, text="Passenger Name").grid(row=0, column=0)
    entry_name = tk.Entry(root)
    entry_name.grid(row=0, column=1)

    tk.Label(root, text="Seat Number").grid(row=1, column=0)
    entry_seat = tk.Entry(root)
    entry_seat.grid(row=1, column=1)

    tk.Label(root, text="Travel Date (yyyy-mm-dd)").grid(row=2, column=0)
    entry_tdate = tk.Entry(root)
    entry_tdate.grid(row=2, column=1)

    tk.Label(root, text="Arrival Date (yyyy-mm-dd)").grid(row=3, column=0)
    entry_adate = tk.Entry(root)
    entry_adate.grid(row=3, column=1)

    tk.Label(root, text="Contact Number").grid(row=4, column=0)
    entry_cno = tk.Entry(root)
    entry_cno.grid(row=4, column=1)

    tk.Label(root, text="Email").grid(row=5, column=0)
    entry_email = tk.Entry(root)
    entry_email.grid(row=5, column=1)

    tk.Label(root, text="Class (Economy/Business/First)").grid(row=6, column=0)
    entry_class = tk.Entry(root)
    entry_class.grid(row=6, column=1)

    tk.Button(root, text="Book Flight", command=submit_booking).grid(row=7, columnspan=2)
    root.mainloop()

def flight_details():
    con = connect_db()
    cur = con.cursor()
    c = input('''Select the Flight Number whose details you want to view:
    1.AF229  | 2.AF871  | 3.AI117   | 4.AI208
    5.BA304  | 6.BA911  | 7.CX712   | 8.CX831
    9.EK378  | 10.EK521 | 11.IND105 | 12.IND302
    13.LH644 | 14.LH759 | 15.QR119  | 16.QR237
    17.SG407 | 18.SG918 | 19.UA739  | 20.UA854
    
Select Flight ID (eg: AF229): ''')
    a = 'SELECT * FROM flights WHERE FNO="{}"'.format(c)
    cur.execute(a)
    b = cur.fetchall()
    print(b)

def flight_cancellation():
    con = connect_db()
    cur = con.cursor()

    def cancel_booking():
        try:
            pid = int(entry_pid.get())
            cur.execute('DELETE FROM bookings WHERE PassengerID={}'.format(pid))
            con.commit()
            messagebox.showinfo("Booking Cancelled", f"Booking with Passenger ID {pid} has been cancelled.")
            root.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid Passenger ID.")

    root = tk.Tk()
    root.title("Cancel Flight Booking")

    tk.Label(root, text="Enter Passenger ID to Cancel:").grid(row=0, column=0)
    entry_pid = tk.Entry(root)
    entry_pid.grid(row=0, column=1)
    tk.Button(root, text="Cancel Booking", command=cancel_booking).grid(row=1, columnspan=2)
    root.mainloop()

def main():
    choice = int(input('''Which of the following do you want to access:
         1. Flight Booking
         2. Flight Details (Arrival/Departure)
         3. Flight Cancellation

Select your choice: '''))
    if choice == 1:
        flight_booking()
    elif choice == 2:
        flight_details()
    elif choice == 3:
        flight_cancellation()
    else:
        print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
