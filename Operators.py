
expression = ""
result_var = None


def set_display(label_var):
    global result_var
    result_var = label_var


def add_value(value):
    global expression
    expression += str(value)
    result_var.set(expression)


def clear():
    global expression
    expression = ""
    result_var.set("0")


def calculate():
    global expression
    try:
        temp_exp = expression.replace("×", "*").replace("÷", "/")
        expression = str(eval(temp_exp))
        result_var.set(expression)
    except:
        result_var.set("Error")
        expression = ""


def toggle_sign():
    global expression
    if expression.startswith("-"):
        expression = expression[1:]
    elif expression:
        expression = "-" + expression
    result_var.set(expression)
