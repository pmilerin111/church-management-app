import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
from tkcalendar import Calendar
import sqlite3
import csv
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from utils import add_member, fetch_members, add_donation, fetch_donations, add_event, fetch_events, get_connection

# --- Functions ---

def get_stats():
    conn = sqlite3.connect("church.db")
    c = conn.cursor()
    
    c.execute("SELECT COUNT(*) FROM members")
    total_members = c.fetchone()[0]
    
    c.execute("SELECT SUM(amount) FROM donations")
    total_donations = c.fetchone()[0] or 0
    
    c.execute("SELECT COUNT(*) FROM events")
    total_events = c.fetchone()[0]
    
    conn.close()
    return total_members, total_donations, total_events

# ---------- Members ----------
def show_members():
    members_win = tk.Toplevel(root)
    members_win.title("Members")
    members_win.geometry("600x400")
    
    tree = ttk.Treeview(members_win, columns=("ID","Name","Age","Gender","Contact"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Gender", text="Gender")
    tree.heading("Contact", text="Contact")
    tree.pack(fill=tk.BOTH, expand=True)
    
    rows = fetch_members()
    for row in rows:
        tree.insert("", tk.END, values=row)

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
    
    def save_member_gui():
        name = name_entry.get()
        age = age_entry.get()
        gender = gender_entry.get()
        contact = contact_entry.get()
        if not name:
            messagebox.showerror("Error", "Name required")
            return
        add_member(name, age, gender, contact)
        messagebox.showinfo("Success", "Member added")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_member_gui, bg="#4CAF50", fg="white").pack(pady=10)

def update_member_form():
    members = fetch_members()
    if not members:
        messagebox.showinfo("Info", "No members to update")
        return

    upd_win = tk.Toplevel(root)
    upd_win.title("Update Member")
    upd_win.geometry("400x350")
    upd_win.configure(bg="#f0f8ff")

    tk.Label(upd_win, text="Select Member ID", bg="#f0f8ff").pack()
    member_ids = [str(m[0]) for m in members]
    selected_id = tk.StringVar()
    selected_id.set(member_ids[0])
    tk.OptionMenu(upd_win, selected_id, *member_ids).pack()

    tk.Label(upd_win, text="New Name", bg="#f0f8ff").pack()
    name_entry = tk.Entry(upd_win)
    name_entry.pack()
    
    tk.Label(upd_win, text="New Age", bg="#f0f8ff").pack()
    age_entry = tk.Entry(upd_win)
    age_entry.pack()
    
    tk.Label(upd_win, text="New Gender", bg="#f0f8ff").pack()
    gender_entry = tk.Entry(upd_win)
    gender_entry.pack()
    
    tk.Label(upd_win, text="New Contact", bg="#f0f8ff").pack()
    contact_entry = tk.Entry(upd_win)
    contact_entry.pack()

    def save_update():
        conn = get_connection()
        c = conn.cursor()
        c.execute("""
            UPDATE members SET name=?, age=?, gender=?, contact=? WHERE id=?
        """, (name_entry.get(), age_entry.get(), gender_entry.get(), contact_entry.get(), selected_id.get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Member updated")
        upd_win.destroy()
    
    tk.Button(upd_win, text="Update", command=save_update, bg="#FFC107", fg="white").pack(pady=10)

def delete_member():
    members = fetch_members()
    if not members:
        messagebox.showinfo("Info", "No members to delete")
        return
    
    del_win = tk.Toplevel(root)
    del_win.title("Delete Member")
    del_win.geometry("300x200")
    del_win.configure(bg="#f0f8ff")

    tk.Label(del_win, text="Select Member ID", bg="#f0f8ff").pack()
    member_ids = [str(m[0]) for m in members]
    selected_id = tk.StringVar()
    selected_id.set(member_ids[0])
    tk.OptionMenu(del_win, selected_id, *member_ids).pack()

    def confirm_delete():
        conn = get_connection()
        c = conn.cursor()
        c.execute("DELETE FROM members WHERE id=?", (selected_id.get(),))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted", "Member deleted")
        del_win.destroy()

    tk.Button(del_win, text="Delete", command=confirm_delete, bg="#F44336", fg="white").pack(pady=10)

def export_members_csv():
    members = fetch_members()
    with open("members_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Name","Age","Gender","Contact"])
        writer.writerows(members)
    messagebox.showinfo("Exported", "Members exported to members_export.csv")

# ---------- Donations ----------
def show_donations():
    donations_win = tk.Toplevel(root)
    donations_win.title("Donations")
    donations_win.geometry("600x400")
    
    tree = ttk.Treeview(donations_win, columns=("ID","Member ID","Amount","Date"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Member ID", text="Member ID")
    tree.heading("Amount", text="Amount")
    tree.heading("Date", text="Date")
    tree.pack(fill=tk.BOTH, expand=True)
    
    rows = fetch_donations()
    for row in rows:
        tree.insert("", tk.END, values=row)

def add_donation_form():
    add_win = tk.Toplevel(root)
    add_win.title("Add Donation")
    add_win.geometry("400x250")
    add_win.configure(bg="#f0f8ff")
    
    tk.Label(add_win, text="Member ID", bg="#f0f8ff").pack()
    member_entry = tk.Entry(add_win)
    member_entry.pack()
    
    tk.Label(add_win, text="Amount", bg="#f0f8ff").pack()
    amount_entry = tk.Entry(add_win)
    amount_entry.pack()
    
    tk.Label(add_win, text="Date (YYYY-MM-DD) Optional", bg="#f0f8ff").pack()
    date_entry = tk.Entry(add_win)
    date_entry.pack()
    
    def save_donation_gui():
        member_id = member_entry.get()
        amount = amount_entry.get()
        date = date_entry.get() or None
        if not member_id or not amount:
            messagebox.showerror("Error", "Member ID and Amount required")
            return
        add_donation(member_id, float(amount), date)
        messagebox.showinfo("Success", "Donation added")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_donation_gui, bg="#2196F3", fg="white").pack(pady=10)

def export_donations_csv():
    donations = fetch_donations()
    with open("donations_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Member ID","Amount","Date"])
        writer.writerows(donations)
    messagebox.showinfo("Exported", "Donations exported to donations_export.csv")

# ---------- Events ----------
def show_events():
    events_win = tk.Toplevel(root)
    events_win.title("Events")
    events_win.geometry("600x400")
    
    tree = ttk.Treeview(events_win, columns=("ID","Title","Date","Description"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Title", text="Title")
    tree.heading("Date", text="Date")
    tree.heading("Description", text="Description")
    tree.pack(fill=tk.BOTH, expand=True)
    
    rows = fetch_events()
    for row in rows:
        tree.insert("", tk.END, values=row)

def add_event_form():
    add_win = tk.Toplevel(root)
    add_win.title("Add Event")
    add_win.geometry("400x300")
    add_win.configure(bg="#f0f8ff")
    
    tk.Label(add_win, text="Title", bg="#f0f8ff").pack()
    title_entry = tk.Entry(add_win)
    title_entry.pack()
    
    tk.Label(add_win, text="Date (YYYY-MM-DD)", bg="#f0f8ff").pack()
    date_entry = tk.Entry(add_win)
    date_entry.pack()
    
    tk.Label(add_win, text="Description", bg="#f0f8ff").pack()
    desc_entry = tk.Entry(add_win)
    desc_entry.pack()
    
    def save_event_gui():
        title = title_entry.get()
        date = date_entry.get()
        desc = desc_entry.get()
        if not title or not date:
            messagebox.showerror("Error", "Title and Date required")
            return
        add_event(title, date, desc)
        messagebox.showinfo("Success", "Event added")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_event_gui, bg="#FF9800", fg="white").pack(pady=10)

def export_events_csv():
    events = fetch_events()
    with open("events_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Title","Date","Description"])
        writer.writerows(events)
    messagebox.showinfo("Exported", "Events exported to events_export.csv")

# ---------- Charts ----------
def show_dashboard_chart():
    total_members, total_donations, total_events = get_stats()
    fig = plt.Figure(figsize=(4,3))
    ax = fig.add_subplot(111)
    ax.bar(["Members","Donations","Events"], [total_members, total_donations, total_events], color=["blue","green","orange"])
    ax.set_title("Church Overview")
    
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(pady=10)

def show_detailed_charts():
    donations = fetch_donations()
    member_ids = [d[1] for d in donations]
    amounts = [d[2] for d in donations]
    
    fig = plt.Figure(figsize=(4,3))
    ax = fig.add_subplot(111)
    if member_ids:
        ax.bar(member_ids, amounts, color="green")
        ax.set_title("Donations per Member")
        ax.set_xlabel("Member ID")
        ax.set_ylabel("Amount")
        canvas = FigureCanvasTkAgg(fig, master=root)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

# ---------- Event Reminders ----------
def event_reminder():
    today = datetime.now().strftime("%Y-%m-%d")
    events = fetch_events()
    todays_events = [e for e in events if e[2] == today]
    if todays_events:
        msg = "Today's Events:\n" + "\n".join([f"{e[1]}: {e[3]}" for e in todays_events])
        messagebox.showinfo("Event Reminder", msg)

# ---------- GUI ----------
root = tk.Tk()
root.title("Church Management Dashboard")
root.geometry("900x700")
root.configure(bg="#f0f8ff")

# Logo
logo = Image.open("logo.png")
logo = logo.resize((120,120))
logo_img = ImageTk.PhotoImage(logo)
logo_label = tk.Label(root, image=logo_img, bg="#f0f8ff")
logo_label.pack(pady=10)

# Welcome
welcome_label = tk.Label(root, text="Welcome to Your Church Management System", font=("Arial", 16, "bold"), bg="#f0f8ff")
welcome_label.pack(pady=5)

# Stats
total_members, total_donations, total_events = get_stats()
stats_label = tk.Label(root, text=f"Total Members: {total_members}  |  Total Donations: ${total_donations}  |  Events: {total_events}", font=("Arial", 12), bg="#f0f8ff")
stats_label.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f8ff")
btn_frame.pack(pady=20)

# Members
tk.Button(btn_frame, text="Members", command=show_members, width=15, bg="#4CAF50", fg="white").grid(row=0, column=0, padx=10, pady=5)
tk.Button(btn_frame, text="Add Member", command=add_member_form, width=15, bg="#4CAF50", fg="white").grid(row=0, column=1, padx=10, pady=5)
tk.Button(btn_frame, text="Update Member", command=update_member_form, width=15, bg="#FFC107", fg="white").grid(row=0, column=2, padx=10, pady=5)
tk.Button(btn_frame, text="Delete Member", command=delete_member, width=15, bg="#F44336", fg="white").grid(row=0, column=3, padx=10, pady=5)
tk.Button(btn_frame, text="Export Members", command=export_members_csv, width=15, bg="#4CAF50", fg="white").grid(row=1, column=0, padx=10, pady=5)

# Donations
tk.Button(btn_frame, text="Donations", command=show_donations, width=15, bg="#2196F3", fg="white").grid(row=2, column=0, padx=10, pady=5)
tk.Button(btn_frame, text="Add Donation", command=add_donation_form, width=15, bg="#2196F3", fg="white").grid(row=2, column=1, padx=10, pady=5)
tk.Button(btn_frame, text="Export Donations", command=export_donations_csv, width=15, bg="#2196F3", fg="white").grid(row=2, column=2, padx=10, pady=5)

# Events
tk.Button(btn_frame, text="Events", command=show_events, width=15, bg="#FF9800", fg="white").grid(row=3, column=0, padx=10, pady=5)
tk.Button(btn_frame, text="Add Event", command=add_event_form, width=15, bg="#FF9800", fg="white").grid(row=3, column=1, padx=10, pady=5)
tk.Button(btn_frame, text="Export Events", command=export_events_csv, width=15, bg="#FF9800", fg="white").grid(row=3, column=2, padx=10, pady=5)

# Charts
show_dashboard_chart()
show_detailed_charts()

# Event reminders
event_reminder()

root.mainloop()
