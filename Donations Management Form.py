# --- Add Donation ---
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
    
    def save_donation():
        from utils import add_donation
        member_id = member_entry.get()
        amount = amount_entry.get()
        date = date_entry.get() or None
        if not member_id or not amount:
            messagebox.showerror("Error", "Member ID and Amount required")
            return
        add_donation(member_id, float(amount), date)
        messagebox.showinfo("Success", "Donation added successfully")
        add_win.destroy()
    
    tk.Button(add_win, text="Save", command=save_donation, bg="#2196F3", fg="white").pack(pady=10)

# --- Export Donations to CSV ---
def export_donations_csv():
    from utils import fetch_donations
    donations = fetch_donations()
    with open("donations_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID","Member ID","Amount","Date"])
        writer.writerows(donations)
    messagebox.showinfo("Exported", "Donations exported to donations_export.csv")
