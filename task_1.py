def evaluate_polynomial(poly_dict, x):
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
    sum = coefficient * (x**degree)
    return sum