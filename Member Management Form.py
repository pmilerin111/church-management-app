import csv
from tkinter import simpledialog

# --- Add Member ---
def add_member_form():
    add_win = tk.Toplevel(root)
    add_win.title("Add Member")
    add_win.geometry("400x300")
    add_win.configure(bg="#f0f8ff")
    
    tk.Label(add_win, text="Name", bg="#f0f8ff").pack()
    name_entry = tk.Entry(add_win)
    name_entry.pack()
    
    tk.Label(add_win, text="Age", bg="#f0f8ff").pack()
    age_entry = tk.Entry(add_win)
    age_entry.pack()
    
    tk.Label(add_win, text="Gender", bg="#f0f8ff").pack()
    gender_entry = tk.Entry(add_win)
    gender_entry.pack()
    
    tk.Label(add_win, text="Contact", bg="#f0f8ff").pack()
    contact_entry = tk.Entry(add_win)
    contact_entry.pack()
    
    def save_member():
        from utils import add_member
        name = name_entry.get()
        age = age_entry.get()
        gender = gender_entry.get()
        contact = contact_entry.get()
        if not name:
            messagebox.showerror("Error", "Name is required")
            return
        add_member(name, age, gender, contact)
        messagebox.showinfo("Success", "Member added successfully")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_member, bg="#4CAF50", fg="white").pack(pady=10)

# --- Export Members to CSV ---
def export_members_csv():
    from utils import fetch_members
    members = fetch_members()
    with open("members_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Name","Age","Gender","Contact"])
        writer.writerows(members)
    messagebox.showinfo("Exported", "Members exported to members_export.csv")
