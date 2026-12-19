
def add(n1, n2):
    return n1 + n2
# TODO: Write out the other 3 functions - subtract, multiply and divide.
def subtract(n1,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1 * n2

def divide(n1,n2):
    return n1/n2

# TODO: Add these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/"
operation = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
# TODO: Use the dictionary operations to perform the calculations. Multiply 4 * 8 using the dictionary.
def calculator():
    import art
    print(art.logo)
    should_continue = True
    num1 = float(input("type the first number: "))

    while should_continue:
        for symbol in operation:
            print(symbol)
        operation_symbol = input("pick an operation: ")
        num2 = float(input("type the next number: "))
        answer = operation[operation_symbol](num1,num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue with {answer},or type 'n' to start new calculator")

        if choice == "y":
            num1 = answer
        elif choice == "n" or " ":
            should_continue = False
            print("\n" * 40)
            calculator()

calculator()