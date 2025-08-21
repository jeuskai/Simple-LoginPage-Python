import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Login Form")
window.geometry('500x500')
window.configure(bg="#FFC5A6")

def login():
    id="230241143"
    password="jisan bhai 69"

    if(id_entry.get()==id and pass_entry.get()==password):
         messagebox.showinfo(title="Login Success", message="You successfully logged in.")
    else:
         messagebox.showerror(title="Faield", message="Failed to log in")



title_label = tk.Label(window, text="🔐 Login Form", 
                       bg="#FFC5A6", 
                       font=("Arial Rounded MT Bold", 28, "bold"),
                       fg="#333")
title_label.pack(pady=40)

frame = tk.Frame(window, bg='#FFC5A6')
frame.pack(pady=20)

id_label = tk.Label(frame, text="User ID:", bg='#FFC5A6', 
                    font=("Arial", 18, "bold"), anchor="w")
id_entry = tk.Entry(frame, font=("Arial", 18), bd=2, relief="solid")

pass_label = tk.Label(frame, text="Password:", bg='#FFC5A6', 
                      font=("Arial", 18, "bold"), anchor="w")
pass_entry = tk.Entry(frame, font=("Arial", 18), bd=2, relief="solid", show="*")

id_label.grid(row=0, column=0, padx=15, pady=15, sticky="w")
id_entry.grid(row=0, column=1, padx=15, pady=15, ipadx=10)

pass_label.grid(row=1, column=0, padx=15, pady=15, sticky="w")
pass_entry.grid(row=1, column=1, padx=15, pady=15, ipadx=10)

login_button = tk.Button(window, text="Log in", 
                         font=("Arial", 16, "bold"),
                         bg="#FF7B54", fg="white",
                         activebackground="#ff9f80",
                         activeforeground="black",
                         relief="flat", 
                         width=12, height=1, bd=0 ,command=login)
login_button.pack(pady=30)

footer_label = tk.Label(window, text="Forgot Password? Click here", 
                        bg="#FFC5A6", fg="blue", 
                        font=("Arial", 12, "italic"), cursor="hand2")
footer_label.pack()

window.mainloop()
