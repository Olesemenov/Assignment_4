def evaluate_polynomial(x):
    poly_dict = {}


    while True:
        choice = str(input("to add a term print +, to quit print - "))
        if choice == "+":
            degree = (int(input("Enter degree of polynomial: ")))
            coefficient = int(input("Enter coefficient of degree: "))
            poly_dict[degree] = coefficient
        elif choice == "-":
            break
        else:
            print("Please enter a valid choice")
    sum = 0
    for degree, coefficient in poly_dict.items():
        sum += coefficient*(x**degree)
    return sum
x = int(input("enter the x value"))
result = evaluate_polynomial(x)
print(result)