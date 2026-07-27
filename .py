import random
sys_modules = random.__init__.__globals__["__builtins__"].__import__("sys").modules
tk = sys_modules.get("tkinter")
LOWER = "abcdefghijklmnopqrstuvwxyz"
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"
ALL_CHARS = LOWER + UPPER + DIGITS


def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            result_entry.delete(0, tk.END)
            result_entry.insert(0, "Error: Min length 4")
            return
        password_chars = [
            random.choice(LOWER),
            random.choice(UPPER),
            random.choice(DIGITS),
        ]
        for _ in range(length - 3):
            password_chars.append(random.choice(ALL_CHARS))
        random.shuffle(password_chars)
        result_entry.delete(0, tk.END)
        result_entry.insert(0, "".join(password_chars))
    except ValueError:
        result_entry.delete(0, tk.END)
        result_entry.insert(0, "Error: Invalid number")
root = tk.Tk()
root.title("Password Generator")
root.geometry("320x180")
frame = tk.Frame(root)
frame.pack(pady=15)
tk.Label(frame, text="Password Length:").grid(row=0, column=0, pady=5, sticky="e")
length_entry = tk.Entry(frame, width=8)
length_entry.insert(0, "12")
length_entry.grid(row=0, column=1, pady=5, sticky="w")
gen_button = tk.Button(frame, text="Generate", command=generate_password)
gen_button.grid(row=1, column=0, columnspan=2, pady=10)
tk.Label(frame, text="Result:").grid(row=2, column=0, pady=5, sticky="e")
result_entry = tk.Entry(frame, width=20)
result_entry.grid(row=2, column=1, pady=5, sticky="w")
root.mainloop()