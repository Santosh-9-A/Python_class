""" 
Password Encrypter:

Libraries being used in this project:

tkinter
hashlib
os
openpyxl

pip install openpyxl

"""
import hashlib
import os
from openpyxl import Workbook, load_workbook
from tkinter import *
from tkinter import messagebox

file_path = "C:/Users/sigde/OneDrive/Desktop/Python/Major_Projects/Users.xlsx"

def encrypt_password(password):
    encrypted_password = hashlib.sha256(password.encode()).hexdigest()
    return encrypted_password


def create_file():
    
    if not os.path.exists(file_path):
        
        wb = Workbook()
        sheet = wb.active
        sheet.title = "Users"
        sheet.append(["Username","Password"])
        wb.save(file_path)


create_file()
def register_user():
    
    username = entry_username.get()
    password = entry_password.get()
    
    if username == "" or password == "":
        
        messagebox.showerror("Error","All fields are required")
    
    encrypted_password = encrypt_password(password)
    wb = load_workbook(file_path)
    sheet = wb.active
    for row in sheet.iter_rows(min_row=2,values_only=True):
        if row[0] == username :
            messagebox.showerror("Error","Username already exists")
            clean()
            return
    sheet.append([username,encrypted_password])
    wb.save(file_path)
    
    messagebox.showinfo("Success","User registered successfully")
    clean()


def login_user():
    
    username = entry_username.get()
    password = entry_password.get()
    
    encrypted_password = encrypt_password(password)
    
    wb = load_workbook(file_path)
    sheet = wb.active
    
    for row in sheet.iter_rows(min_row=2,values_only=True):
        if username == row[0] and encrypted_password == row[1]:
           
            messagebox.showinfo("Success","Login successful")
            clean()
            return
        
   
    messagebox.showerror("Error","Login failed")
    clean()


def clean():
    entry_username.delete(0,END)
    entry_password.delete(0,END)


root = Tk()
root.title("Secured Login System")
root.geometry("600x400")
root.resizable(False,False)

Label(root,width = 25, text = "Username").pack(pady = 10)
entry_username = Entry(root)
entry_username.pack(pady = 30)

Label(root, width = 25, text = "Password").pack(pady = 10)
entry_password = Entry(root,show = "*")
entry_password.pack(pady = 30)


Button(root, text = "Register", width = 20, command = register_user).pack(pady = 25)

Button(root, text= "Login", width = 20, command = login_user ).pack(pady = 25)

root.mainloop()
    
    