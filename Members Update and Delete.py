# --- Update Member ---
def update_member_form():
    from utils import fetch_members, add_member, get_connection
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
        messagebox.showinfo("Success", "Member updated successfully")
        upd_win.destroy()
    
    tk.Button(upd_win, text="Update", command=save_update, bg="#FFC107", fg="white").pack(pady=10)

# --- Delete Member ---
def delete_member():
    from utils import fetch_members, get_connection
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
        messagebox.showinfo("Deleted", "Member deleted successfully")
        del_win.destroy()

    tk.Button(del_win, text="Delete", command=confirm_delete, bg="#F44336", fg="white").pack(pady=10)
