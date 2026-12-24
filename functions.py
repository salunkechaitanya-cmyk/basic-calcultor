#this is the basic calculator project and this file contain the basic functions (+,-,x,%).



def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "x":
        return num1 * num2
    elif operator == "%":
        if num2 == 0:
            return "Undefined:"
        return num1 / num2
    else:
        return "Invalid operator."
print ("-Basic calculator- by Chaitanya")
while True:
    try:
        num1, operator, num2 = input("Enter calculation: ").split()

        num1 = float(num1)
        num2 = float(num2)
        print("Result:" , calculate(num1, num2, operator))
    except ValueError:
        print("Error: Please enter an valid Number")

    again = input("Calculate again? (yes/no):")        
    if again.lower() != "yes":
        print("Good Bye!")
        break
    

    



