import tkinter as tk

root = tk.Tk()
root.title("Modern Calculator")
root.geometry("360x520")
root.configure(bg="#171717")
root.resizable(False, False)

expression = ""

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("0")

def delete():
    global expression
    expression = expression[:-1]
    display_var.set(expression if expression else "0")

def calculate():
    global expression
    try:
        result = eval(expression)
        expression = str(result)
        display_var.set(expression)
    except:
        expression = ""
        display_var.set("Error")

display_var = tk.StringVar(value="0")

display = tk.Label(
    root,
    textvariable=display_var,
    font=("Arial", 28, "bold"),
    bg="#252525",
    fg="white",
    anchor="e",
    padx=15
)
display.pack(fill="both", padx=15, pady=20, ipady=25)

buttons = [
    ["C", "DEL", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

for row in buttons:
    frame = tk.Frame(root, bg="#171717")
    frame.pack(expand=True, fill="both")

    for item in row:
        if item == "C":
            command = clear
            color = "#9B59B6"
        elif item == "DEL":
            command = delete
            color = "#9B59B6"
        elif item == "=":
            command = calculate
            color = "#2878D0"
        else:
            command = lambda x=item: press(x)
            color = "#333333" if item not in ["+", "-", "*", "/", "%"] else "#6040A0"

        tk.Button(
            frame,
            text=item,
            font=("Arial", 17, "bold"),
            bg=color,
            fg="white",
            activebackground="#777777",
            activeforeground="white",
            relief="flat",
            command=command
        ).pack(side="left", expand=True, fill="both", padx=4, pady=4)

root.mainloop()
