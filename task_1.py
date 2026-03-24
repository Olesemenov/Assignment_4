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
    sum = 0
    for degree, coefficient in poly_dict.items():
        sum += coefficient*(x**degree)
    return sum
x = float(input("enter the x value"))
my_poly = {0: -10, 2: 3, 4: 1}
result_1 = evaluate_polynomial(my_poly, 2)
result_2 = evaluate_polynomial(my_poly, -1.5)
print(result_1, result_2)