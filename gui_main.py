import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from backend.user_ops import register_user, authenticate
from backend.vehicle_ops import list_vehicles
from backend.booking_ops import rent_vehicle, view_bookings, view_all_bookings

current_user = None

# ----------------- MAIN WINDOW -----------------
root = tk.Tk()
root.title("Car & Bike Rental System")
root.geometry("1200x700")       # Initial size
root.state('zoomed')             # Start maximized
root.resizable(True, True)
root.configure(bg="#f0f2f5")

# ----------------- STYLES -----------------
style = ttk.Style()
style.theme_use('clam')
style.configure("TButton", font=("Helvetica", 11, "bold"), padding=6)
style.configure("TLabel", font=("Helvetica", 11))
style.configure("Treeview.Heading", font=("Helvetica", 11, "bold"))
style.configure("Treeview", font=("Helvetica", 10), rowheight=25)

# ----------------- CONTAINER -----------------
container = tk.Frame(root, bg="#f0f2f5")
container.pack(fill="both", expand=True, padx=20, pady=20)
frames = {}

def show_frame(name):
    frame = frames[name]
    frame.tkraise()

# ----------------- LOGIN FRAME -----------------
login_frame = tk.Frame(container, bg="#ffffff", bd=2, relief="groove")
frames["login"] = login_frame
login_frame.grid(row=0,column=0,sticky="nsew")
tk.Label(login_frame, text="Login", font=("Helvetica", 24, "bold"), bg="#ffffff").pack(pady=30)
tk.Label(login_frame, text="Email or Contact:", bg="#ffffff").pack(pady=5)
login_identifier = tk.Entry(login_frame, width=40); login_identifier.pack(pady=5)
tk.Label(login_frame, text="Password:", bg="#ffffff").pack(pady=5)
login_password = tk.Entry(login_frame, show="*", width=40); login_password.pack(pady=5)

def do_login():
    global current_user
    user = authenticate(login_identifier.get(), login_password.get())
    if user:
        current_user = {"user_id": user[0], "name": user[1]}
        messagebox.showinfo("Success", f"Welcome {user[1]}!")
        show_frame("vehicles")
        load_vehicles()
    else:
        messagebox.showerror("Error","Login failed")

tk.Button(login_frame, text="Login", command=do_login, width=20).pack(pady=15)
tk.Button(login_frame, text="Go to Register", command=lambda: show_frame("register")).pack()

# ----------------- REGISTER FRAME -----------------
register_frame = tk.Frame(container, bg="#ffffff", bd=2, relief="groove")
frames["register"] = register_frame
register_frame.grid(row=0,column=0,sticky="nsew")
tk.Label(register_frame, text="Register", font=("Helvetica", 24, "bold"), bg="#ffffff").pack(pady=20)

entries = {}
labels = ["Name","Email","Contact","Password","ID Verification","Address"]
for label in labels:
    tk.Label(register_frame, text=label+":", bg="#ffffff").pack(anchor="w", padx=50, pady=2)
    ent = tk.Entry(register_frame, show="*" if label=="Password" else None, width=40)
    ent.pack(padx=50, pady=2)
    entries[label] = ent

def do_register():
    success,msg = register_user(
        entries["Name"].get(), entries["Email"].get(),
        entries["Contact"].get(), entries["Password"].get(),
        entries["ID Verification"].get(), entries["Address"].get()
    )
    if success:
        messagebox.showinfo("Success", msg)
        show_frame("login")
    else:
        messagebox.showerror("Error", msg)

tk.Button(register_frame, text="Register", command=do_register, width=20).pack(pady=15)
tk.Button(register_frame, text="Go to Login", command=lambda:show_frame("login")).pack()

# ----------------- VEHICLES FRAME -----------------
vehicles_frame = tk.Frame(container, bg="#f0f2f5")
frames["vehicles"] = vehicles_frame
vehicles_frame.grid(row=0,column=0,sticky="nsew")
tk.Label(vehicles_frame, text="Available Vehicles", font=("Helvetica", 24, "bold"), bg="#f0f2f5").pack(pady=15)

# Filters
filter_frame = tk.Frame(vehicles_frame, bg="#d0e1f9", bd=1, relief="ridge")
filter_frame.pack(pady=10, fill="x", padx=20)
tk.Label(filter_frame, text="Type:", bg="#d0e1f9").grid(row=0,column=0,padx=5,pady=5)
vehicle_type_var = tk.StringVar()
ttk.Combobox(filter_frame,textvariable=vehicle_type_var,values=["","Car","Bike"], width=12).grid(row=0,column=1,padx=5)
tk.Label(filter_frame, text="Location:", bg="#d0e1f9").grid(row=0,column=2,padx=5)
location_var = tk.StringVar()
ttk.Combobox(filter_frame,textvariable=location_var,values=["","Delhi","Mumbai","Bangalore","Chennai"], width=15).grid(row=0,column=3,padx=5)
tk.Button(filter_frame, text="Apply Filters", command=lambda: load_vehicles(), width=15).grid(row=0,column=4,padx=10)

# Vehicle Table
columns=("ID","Type","Name","Model","Color","Reg No","Price","Location")
tree=ttk.Treeview(vehicles_frame, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col,width=120, anchor="center")
tree.pack(fill="both", expand=True, padx=20, pady=10)

scrollbar = ttk.Scrollbar(vehicles_frame, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Payment
payment_var = tk.StringVar(value="Cash")
payment_frame = tk.Frame(vehicles_frame, bg="#f0f2f5")
payment_frame.pack(pady=5)
tk.Label(payment_frame, text="Payment Mode:", bg="#f0f2f5").pack(side="left", padx=5)
ttk.Combobox(payment_frame,textvariable=payment_var,values=["Cash","Card","UPI","Wallet"], width=12).pack(side="left", padx=5)

def load_vehicles():
    for i in tree.get_children():
        tree.delete(i)
    vehicles=list_vehicles(vehicle_type_var.get(), location_var.get())
    for v in vehicles:
        tree.insert("", "end", values=(v["vehicle_id"],v["type"],v["name"],v["model"],v["color"],v["registration_number"],v["price_per_day"],v["location"]))

def book_selected():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Warning","Select a vehicle")
        return
    vehicle_id = tree.item(selected)["values"][0]
    start_date = simpledialog.askstring("Start Date","Enter start date (YYYY-MM-DD)")
    end_date = simpledialog.askstring("End Date","Enter end date (YYYY-MM-DD)")
    if not start_date or not end_date:
        return
    success,msg,_ = rent_vehicle(current_user["user_id"],vehicle_id,start_date,end_date,payment_var.get())
    if success:
        messagebox.showinfo("Success", msg)
        load_vehicles()
    else:
        messagebox.showerror("Error", msg)

tk.Button(vehicles_frame, text="Rent Selected Vehicle", command=book_selected, width=25).pack(pady=5)
tk.Button(vehicles_frame, text="View My Bookings", command=lambda:[load_my_bookings(), show_frame("my_bookings")], width=25).pack(pady=5)
tk.Button(vehicles_frame, text="Show All Bookings", command=lambda:[load_all_bookings(), show_frame("all_bookings")], width=25).pack(pady=5)
tk.Button(vehicles_frame, text="Logout", command=lambda:show_frame("login"), width=25).pack(pady=5)

# ----------------- My Bookings Frame -----------------
my_bookings_frame = tk.Frame(container, bg="#f0f2f5")
frames["my_bookings"] = my_bookings_frame
my_bookings_frame.grid(row=0,column=0,sticky="nsew")
tk.Label(my_bookings_frame, text="My Bookings", font=("Helvetica", 24, "bold"), bg="#f0f2f5").pack(pady=15)

booking_columns = ("Booking ID","Vehicle Name","Model","Start Date","End Date","Total Price","Payment Mode","Status")
booking_tree = ttk.Treeview(my_bookings_frame, columns=booking_columns, show="headings", height=15)
for col in booking_columns:
    booking_tree.heading(col, text=col)
    booking_tree.column(col,width=120, anchor="center")
booking_tree.pack(fill="both", expand=True, padx=20, pady=10)

def load_my_bookings():
    for i in booking_tree.get_children():
        booking_tree.delete(i)
    bookings = view_bookings(current_user["user_id"])
    for b in bookings:
        booking_tree.insert("", "end", values=(b["booking_id"],b["name"],b["model"],b["start_date"],b["end_date"],b["total_price"],b["payment_mode"],b.get("booking_status","booked")))

tk.Button(my_bookings_frame, text="Back to Vehicles", command=lambda: show_frame("vehicles"), width=25).pack(pady=10)

# ----------------- All Bookings Frame -----------------
all_bookings_frame = tk.Frame(container, bg="#f0f2f5")
frames["all_bookings"] = all_bookings_frame
all_bookings_frame.grid(row=0,column=0,sticky="nsew")
tk.Label(all_bookings_frame, text="All Bookings", font=("Helvetica", 24, "bold"), bg="#f0f2f5").pack(pady=15)

all_booking_columns = ("Booking ID","User Name","Vehicle Name","Model","Start Date","End Date","Total Price","Payment Mode","Status")
all_booking_tree = ttk.Treeview(all_bookings_frame, columns=all_booking_columns, show="headings", height=15)
for col in all_booking_columns:
    all_booking_tree.heading(col,text=col)
    all_booking_tree.column(col,width=120, anchor="center")
all_booking_tree.pack(fill="both", expand=True, padx=20, pady=10)

def load_all_bookings():
    for i in all_booking_tree.get_children():
        all_booking_tree.delete(i)
    bookings = view_all_bookings()
    for b in bookings:
        all_booking_tree.insert("", "end", values=(b["booking_id"],b["user_name"],b["vehicle_name"],b["model"],b["start_date"],b["end_date"],b["total_price"],b["payment_mode"],b.get("booking_status","booked")))

tk.Button(all_bookings_frame, text="Back to Vehicles", command=lambda: show_frame("vehicles"), width=25).pack(pady=10)

# ----------------- START APP -----------------
show_frame("login")
root.mainloop()
