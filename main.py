import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox
import mysql.connector

def app_dir() -> Path: 
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).parent

APP_DIR = app_dir()

def create_database(host, user, password, entry_db):
    db_name = entry_db.get()
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE {db_name}")
        messagebox.showinfo("Success", f"Database '{db_name}' created!")
        cursor.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))


    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES")
        dbs = cursor.fetchall()
        text_area.config(state='normal')
        text_area.delete(1.0, tk.END)
        for db in dbs:
            text_area.insert(tk.END, db[0] + '\n')
        text_area.config(state='disabled')
        cursor.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))
 
def show_login(root):
    for widget in root.winfo_children():
        widget.destroy()
    login_frame = tk.Frame(root)
    login_frame.grid(row=0, column=0, sticky='nsew')
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    for i in range(7):
        login_frame.grid_rowconfigure(i, weight=1 if i in [0, 6] else 0)
    for i in range(3):
        login_frame.grid_columnconfigure(i, weight=1 if i in [0, 2] else 0)

    tk.Label()

    tk.Label(login_frame, text="Host:").grid(row=1, column=0, sticky='e', padx=5, pady=2)
    entry_host = tk.Entry(login_frame)
    entry_host.grid(row=1, column=1, sticky='w', padx=5, pady=2)
    entry_host.insert(0, "localhost")

    tk.Label(login_frame, text="User:").grid(row=2, column=0, sticky='e', padx=5, pady=2)
    entry_user = tk.Entry(login_frame)
    entry_user.grid(row=2, column=1, sticky='w', padx=5, pady=2)
    entry_user.insert(0, "root")

    tk.Label(login_frame, text="Password:").grid(row=3, column=0, sticky='e', padx=5, pady=2)
    entry_password = tk.Entry(login_frame, show="*")
    entry_password.grid(row=3, column=1, sticky='w', padx=5, pady=2)

    error_label = tk.Label(login_frame, text="", fg="red")
    error_label.grid(row=5, column=0, columnspan=2)

    def try_login():
        host = entry_host.get()
        user = entry_user.get()
        password = entry_password.get()
        try:
            conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password
            )
            conn.close()
            show_main(root, host, user, password)
        except Exception as e:
            error_label.config(text=f"Incorrect Password")

    tk.Button(login_frame, text="Login", command=try_login).grid(row=4, column=0, columnspan=2, padx=5, pady=2)
    root.bind('<Return>', lambda event: try_login())
    root.minsize(520, 520)

def show_main(root, host, user, password):
    for widget in root.winfo_children():
        widget.destroy()
    main_frame = tk.Frame(root)
    main_frame.grid(row=0, column=0, sticky='nsew')
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    for i in range(4):
        main_frame.grid_rowconfigure(i, weight=1)
    for i in range(2):
        main_frame.grid_columnconfigure(i, weight=1)

    tk.Label(main_frame, text="Database Name:").grid(row=0, column=0, sticky='e')
    entry_db = tk.Entry(main_frame)
    entry_db.grid(row=0, column=1, sticky='w')

    tk.Button(
        main_frame,
        text="Create Database",
        command=lambda: create_database(host, user, password, entry_db)
    ).grid(row=1, column=0, columnspan=2)

    tk.Button(
        main_frame,
        text="List Databases",
        command=lambda: show_db_list(root, host, user, password)
    ).grid(row=2, column=0, columnspan=2, pady=10)

    root.minsize(400, 200)

def show_db_list(root, host, user, password):
    for widget in root.winfo_children():
        widget.destroy()
    db_frame = tk.Frame(root)
    db_frame.grid(row=0, column=0, sticky='nsew')
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    for i in range(3):
        db_frame.grid_rowconfigure(i, weight=1)
    for i in range(2):
        db_frame.grid_columnconfigure(i, weight=1)

    listbox = tk.Listbox(db_frame, height=15, width=50, selectmode=tk.SINGLE)
    listbox.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky='nsew')
    try:
        conn = mysql.connector.connect(host=host, user=user, password=password)
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES")
        dbs = cursor.fetchall()
        for db in dbs:
            listbox.insert(tk.END, db[0])
        cursor.close()
        conn.close()
    except Exception as e:
        listbox.insert(tk.END, f"Error: {str(e)}")

    tk.Button(
        db_frame,
        text="Back",
        command=lambda: show_main(root, host, user, password)
    ).grid(row=1, column=0, columnspan=2)
    return db_frame
    
if __name__ == "__main__":
    root = tk.Tk()
    root.title("EasyDB - MySQL Database Manager")
    show_login(root)
    root.mainloop()