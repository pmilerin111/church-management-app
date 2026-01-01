# --- Add Event ---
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
    
    def save_event():
        from utils import add_event
        title = title_entry.get()
        date = date_entry.get()
        desc = desc_entry.get()
        if not title or not date:
            messagebox.showerror("Error", "Title and Date required")
            return
        add_event(title, date, desc)
        messagebox.showinfo("Success", "Event added successfully")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_event, bg="#FF9800", fg="white").pack(pady=10)

# --- Export Events to CSV ---
def export_events_csv():
    from utils import fetch_events
    events = fetch_events()
    with open("events_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Title","Date","Description"])
        writer.writerows(events)
    messagebox.showinfo("Exported", "Events exported to events_export.csv")
