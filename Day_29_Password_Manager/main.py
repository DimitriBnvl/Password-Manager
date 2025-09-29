from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = [random.choice(letters) for _ in range(nr_letters)]

    password_list += [random.choice(symbols) for _ in range(nr_symbols)]

    password_list += [random.choice(numbers) for _ in range(nr_numbers)]

    random.shuffle(password_list)

    generated_password = "".join(password_list)
    password_entry.delete(0, END)
    password_entry.insert(0, generated_password)
    pyperclip.copy(generated_password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": email,
        "password": password
             }
    }
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="", message="Please fill in the missing fields.")
    else:
        is_ok = messagebox.askokcancel(title="", message=f"These are the details you have provided.\n\nWebsite: {website} \nEmail: {email} \nPassword: {password} \n\nIs it ok to save?")
        if is_ok:
            try:
                with open("data.json", "r") as data_file:
                    data = json.load(data_file)
                    data.update(new_data)

            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)
                    website_entry.delete(0, END)
                    password_entry.delete(0, END)

            else:
                with open("data.json", "w") as data_file:
                    json.dump(data, data_file, indent=4)

            finally:
                    website_entry.delete(0, END)
                    password_entry.delete(0, END)

    # ---------------------------- FIND PASSWORD ------------------------------- #
def find_password():
    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
            website = website_entry.get()
            email = data[website]["email"]
            password = data[website]["password"]

    except KeyError:
        messagebox.showinfo(title="", message="This website has not been saved in MyPass.")

    except FileNotFoundError:
        messagebox.showinfo(title="", message="Please first enter a username, email and/or password to be saved.")

    else:
        if website in data:
            messagebox.showinfo(title="", message=f"Email: {email}\nPassword: {password}")

    # ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20, bg="white")

#Logo canvas
canvas = Canvas(window, width=200, height=200, highlightbackground="white", bg="white")
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(column=1, row=0)

#Website label
website_label = Label(window, text="Website:", fg="black", bg="white")
website_label.grid(column=0, row=1)

#Email/Username label
email_label = Label(window, text="Email/Username:", fg="black", bg="white")
email_label.grid(column=0, row=2)

#Passowrd label
password_label = Label(window, text="Password:", fg="black", bg="white")
password_label.grid(column=0, row=3)

# Website entry
website_entry = Entry(window, bg="white", fg="black", highlightbackground="white", width=21)
website_entry.grid(column=1, row=1)
website_entry.focus()


# Email/Username entry
email_entry = Entry(window, bg="white", highlightbackground="white", fg="black", width=38)
email_entry.insert(0, "dimitribonneville1@gmail.com")
email_entry.grid(column=1, row=2, columnspan=2)

# Password entry
password_entry = Entry(window, bg="white", highlightbackground="white", fg="black", width=21)
password_entry.grid(column=1, row=3)

# Generate button
generate_button = Button(window, text="Generate Password", bg="white", highlightbackground="white", command=generate)
generate_button.grid(column=2, row=3)

#Add button
add_button = Button(window, text="Add Password", bg="white", highlightbackground="white", width=36, command=save)
add_button.grid(column=1, row=4, columnspan=2)

#Search button
search_button = Button(window, text="Search", bg="white", highlightbackground="white", width=13, command=find_password)
search_button.grid(column=2, row=1)

window.mainloop()