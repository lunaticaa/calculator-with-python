import math
import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)  # 5
column_count = len(button_values[0])  # 4

# colors' code of calculator
# #d4d4d2 #1c1c1c #505050 #ff9500

light_gray = "#d4d4d2"
black_color = "#1c1c1c"
dark_gray = "#505050"
orange_color = "#ff9500"
color_white = "white"

# window setup
window = tkinter.Tk()  # create window
window.title("calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=black_color,
    foreground=color_white,
    anchor="e",
    width=column_count,
)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# buttons
for row in range(row_count):
    for col in range(column_count):
        value = button_values[row][col]
        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count - 1,
            height=1,
            command=lambda value=value: button_clicked(value),
        )
        if value in top_symbols:
            button.config(foreground=black_color, background=light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=orange_color)
        else:
            button.config(foreground=color_white, background=dark_gray)
        button.grid(row=row + 1, column=col)
# backspace button
backspace_button = tkinter.Button(
    frame,
    text="⌫",
    font=("Arial", 30),
    height=1,
    foreground=black_color,
    background=light_gray,
    command=lambda: button_clicked("⌫"),
)
backspace_button.grid(row=row_count + 1, column=0, columnspan=column_count, sticky="we")

frame.pack()

# A+B, A/B, A-B, A*B
A = "0"
B = None
operator = None


def clear_all():
    global A, B, operator
    A = "0"
    B = None
    operator = None


def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_clicked(value):
    global top_symbols, right_symbols, label, A, B, operator
    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)
                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(numA / numB)

                clear_all()

        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            operator = value
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    elif value == "√":
        number = float(label["text"])
        if number < 0:
            label["text"] = "Error"
        else:
            label["text"] = remove_zero_decimal(math.sqrt(number))

    elif value == "⌫":
        text = label["text"][:-1]
        if text == "" or text == "-":
            text = "0"
        label["text"] = text
    else:  # digit or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value  # replace 0
            else:
                label["text"] += value  # append digit


# centre the window
window.update()  # update window with the new size dimension
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
window_x = int((screen_width / 2 - (window_width / 2)))
window_y = int((screen_height / 2 - (window_height / 2)))

# format "(w)x(h)+(x)+y"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
