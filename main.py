import tkinter as tk
from tkinter import messagebox, simpledialog
from database import initialize_db, register_user, validate_login, add_member, add_event, add_donation, get_members

# --- Initialize database ---
initialize_db()

# --- Root window ---
root = tk.Tk()
root.title("Church Management App")
root.geometry("500x500")

current_user = None

# --- Frames ---
login_frame = tk.Frame(root, bg="#f2f2f2")      # light grey
register_frame = tk.Frame(root, bg="#f2f2f2")   # light grey
dashboard_frame = tk.Frame(root, bg="#e6f7ff")  # light blue

for frame in (login_frame, register_frame, dashboard_frame):
    frame.grid(row=0, column=0, sticky="nsew")

# --- Frame switcher ---
def show_frame(frame):
    frame.tkraise()

# -----------------------------
# --- Dashboard functions ---
# -----------------------------
def add_member_gui():
    name = simpledialog.askstring("Member Name", "Enter member name:")
    phone = simpledialog.askstring("Phone", "Enter phone:")
    email = simpledialog.askstring("Email", "Enter email:")
    if name:
        add_member(name, phone, email)
        messagebox.showinfo("Success", "Member added!")

def add_event_gui():
    title = simpledialog.askstring("Event Title", "Enter event title:")
    date = simpledialog.askstring("Event Date", "Enter event date (YYYY-MM-DD):")
    desc = simpledialog.askstring("Description", "Enter description:")
    if title:
        add_event(title, date, desc)
        messagebox.showinfo("Success", "Event added!")

def add_donation_gui():
    members = get_members()
    if not members:
        messagebox.showwarning("Warning", "No members available!")
        return
    member_list = "\n".join([f"{m[0]}: {m[1]}" for m in members])
    member_id = simpledialog.askinteger("Member ID", f"Select member ID:\n{member_list}")
    amount = simpledialog.askfloat("Amount", "Enter donation amount:")
    date = simpledialog.askstring("Date", "Enter donation date (YYYY-MM-DD):")
    if member_id and amount:
        add_donation(member_id, amount, date)
        messagebox.showinfo("Success", "Donation recorded!")

# -----------------------------
# --- Login Frame ---
# -----------------------------
tk.Label(login_frame, text="Login", font=("Arial", 24), bg="#f2f2f2").pack(pady=20)
login_username = tk.Entry(login_frame, font=("Arial", 14))
login_username.pack(pady=5)
login_username.insert(0, "Username")
login_password = tk.Entry(login_frame, show="*", font=("Arial", 14))
login_password.pack(pady=5)
login_password.insert(0, "password")

def do_login():
    global current_user
    username = login_username.get()
    password = login_password.get()
    if validate_login(username, password):
        current_user = username
        show_frame(dashboard_frame)
    else:
        messagebox.showerror("Error", "Invalid username or password")

tk.Button(login_frame, text="Login", command=do_login,
          bg="#2196F3", fg="white", font=("Arial", 14), width=20).pack(pady=10)

tk.Button(login_frame, text="Register", command=lambda: show_frame(register_frame),
          bg="#4CAF50", fg="white", font=("Arial", 14), width=20).pack(pady=5)

# -----------------------------
# --- Register Frame ---
# -----------------------------
tk.Label(register_frame, text="Register", font=("Arial", 24), bg="#f2f2f2").pack(pady=20)
reg_username = tk.Entry(register_frame, font=("Arial", 14))
reg_username.pack(pady=5)
reg_username.insert(0, "Username")
reg_password = tk.Entry(register_frame, show="*", font=("Arial", 14))
reg_password.pack(pady=5)
reg_password.insert(0, "password")

def do_register():
    username = reg_username.get()
    password = reg_password.get()
    if register_user(username, password):
        messagebox.showinfo("Success", "User registered! Please login.")
        show_frame(login_frame)
    else:
        messagebox.showerror("Error", "Username already exists")

tk.Button(register_frame, text="Register", command=do_register,
          bg="#4CAF50", fg="white", font=("Arial", 14), width=20).pack(pady=10)

tk.Button(register_frame, text="Back to Login", command=lambda: show_frame(login_frame),
          bg="#f44336", fg="white", font=("Arial", 14), width=20).pack(pady=5)

# -----------------------------
# --- Dashboard Frame ---
# -----------------------------
tk.Label(dashboard_frame, text="Dashboard", font=("Arial", 24), bg="#e6f7ff").pack(pady=20)

tk.Button(dashboard_frame, text="Add Member", command=add_member_gui,
          bg="#4CAF50", fg="white", font=("Arial", 14), width=20).pack(pady=10)

tk.Button(dashboard_frame, text="Add Event", command=add_event_gui,
          bg="#2196F3", fg="white", font=("Arial", 14), width=20).pack(pady=10)

tk.Button(dashboard_frame, text="Add Donation", command=add_donation_gui,
          bg="#FF9800", fg="white", font=("Arial", 14), width=20).pack(pady=10)

tk.Button(dashboard_frame, text="Logout", command=lambda: show_frame(login_frame),
          bg="#f44336", fg="white", font=("Arial", 14), width=20).pack(pady=20)

# -----------------------------
# --- Show initial frame ---
# -----------------------------
show_frame(login_frame)
root.mainloop()
