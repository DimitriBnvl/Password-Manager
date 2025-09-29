import tkinter as tk

def custom_messagebox(title, message):
    top = tk.Toplevel()
    top.title(title)
    top.grab_set()  # block other windows until closed
    top.resizable(False, False)

    # Use a Label with no wrapping so the message stays in one line
    lbl = tk.Label(top, text=message, anchor="w", justify="left")
    lbl.pack(padx=20, pady=10)

    btn = tk.Button(top, text="OK", command=top.destroy, width=10)
    btn.pack(pady=10)

    # Center the popup
    top.update_idletasks()
    w = top.winfo_width()
    h = top.winfo_height()
    x = (top.winfo_screenwidth() // 2) - (w // 2)
    y = (top.winfo_screenheight() // 2) - (h // 2)
    top.geometry(f"+{x}+{y}")

root = tk.Tk()
root.withdraw()  # hide the root window

email = "this.is.a.very.long.email.address@exampledomain.com"
custom_messagebox("Email Address", email)

root.mainloop()
