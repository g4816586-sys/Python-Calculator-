import tkinter
import math

button_values = [
      ["AC", "+/-", "%", "÷"],
      ["7", "8", "9", "x"],
      ["4", "5", "6", "-"],
      ["1", "2", "3", "+"],
      ["0", ".", "√", "="]
    ]

right_symbols = ["÷", "x", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4
 

color_pink = "#ffe4e1"
color_white = "white"
color_gray = "#d3d3d3"
color_black = "#000000"
color_dark_gray = "#a9a9a9"

#window setup

window = tkinter.Tk() #creates the window
window.title("Cute calculator") #sets the title of the window
window.resizable(False, False) #prevents the window from being resized
 
#display setup

frame = tkinter.Frame(window, bg=color_pink, width=400, height=100) #creates a frame to hold the display
frame.grid(row=0, column=0, columnspan=column_count, sticky="nsew", padx=5, pady=5)
label = tkinter.Label(frame, text="0", font=("Arial", 24), bg=color_pink, fg=color_black, anchor="e") #creates a label to display the current value
label.pack(fill="both", expand=True, padx=10, pady=10)

# Calculator state
display_value = "0"
previous_value = ""
operation = None
should_reset_display = False

def update_display(value):
    global display_value
    display_value = value
    label.config(text=display_value)

def on_number_click(num):
    global display_value, should_reset_display
    
    if should_reset_display:
        display_value = str(num)
        should_reset_display = False
    else:
        if display_value == "0":
            display_value = str(num)
        else:
            display_value += str(num)
    
    update_display(display_value)

def on_decimal_click():
    global display_value, should_reset_display
    
    if should_reset_display:
        display_value = "0."
        should_reset_display = False
    else:
        if "." not in display_value:
            display_value += "."
    
    update_display(display_value)

def on_operation_click(op):
    global display_value, previous_value, operation, should_reset_display
    
    if operation and not should_reset_display:
        calculate()
    
    previous_value = display_value
    operation = op
    should_reset_display = True

def calculate():
    global display_value, previous_value, operation, should_reset_display
    
    if operation is None or should_reset_display:
        return
    
    try:
        prev = float(previous_value)
        current = float(display_value)
        result = 0
        
        if operation == "+":
            result = prev + current
        elif operation == "-":
            result = prev - current
        elif operation == "x":
            result = prev * current
        elif operation == "÷":
            if current == 0:
                display_value = "Error"
                update_display(display_value)
                return
            result = prev / current
        
        # Format result
        if result == int(result):
            display_value = str(int(result))
        else:
            display_value = str(round(result, 10))
        
        update_display(display_value)
        operation = None
        should_reset_display = True
    except:
        display_value = "Error"
        update_display(display_value)

def on_equals_click():
    calculate()

def on_ac_click():
    global display_value, previous_value, operation, should_reset_display
    display_value = "0"
    previous_value = ""
    operation = None
    should_reset_display = False
    update_display(display_value)

def on_percent_click():
    global display_value
    try:
        value = float(display_value)
        display_value = str(value / 100)
        update_display(display_value)
    except:
        display_value = "Error"
        update_display(display_value)

def on_toggle_sign_click():
    global display_value
    try:
        value = float(display_value)
        display_value = str(-value)
        update_display(display_value)
    except:
        display_value = "Error"
        update_display(display_value)

def on_sqrt_click():
    global display_value
    try:
        value = float(display_value)
        if value < 0:
            display_value = "Error"
        else:
            result = math.sqrt(value)
            if result == int(result):
                display_value = str(int(result))
            else:
                display_value = str(round(result, 10))
        update_display(display_value)
    except:
        display_value = "Error"
        update_display(display_value)

# Create buttons
for row in range(row_count):
    for col in range(column_count):
        button_text = button_values[row][col]
        
        # Determine button color
        if button_text in top_symbols:
            bg_color = color_gray
        elif button_text in right_symbols:
            bg_color = color_dark_gray
        else:
            bg_color = color_white
        
        # Create button
        btn = tkinter.Button(
            window, 
            text=button_text, 
            font=("Arial", 18),
            bg=bg_color,
            fg=color_black,
            border=2,
            height=3,
            width=8,
            activebackground=color_gray
        )
        
        btn.grid(row=row+1, column=col, padx=2, pady=2, sticky="nsew")
        
        # Bind button click
        if button_text == "AC":
            btn.config(command=on_ac_click)
        elif button_text == "+/-":
            btn.config(command=on_toggle_sign_click)
        elif button_text == "%":
            btn.config(command=on_percent_click)
        elif button_text == "√":
            btn.config(command=on_sqrt_click)
        elif button_text == "=":
            btn.config(command=on_equals_click)
        elif button_text == ".":
            btn.config(command=on_decimal_click)
        elif button_text in ["+", "-", "x", "÷"]:
            btn.config(command=lambda op=button_text: on_operation_click(op))
        else:  # Numbers 0-9
            btn.config(command=lambda num=button_text: on_number_click(num))

# Configure grid weights for proper sizing
for row in range(row_count + 1):
    window.grid_rowconfigure(row, weight=1)
for col in range(column_count):
    window.grid_columnconfigure(col, weight=1)

window.mainloop()