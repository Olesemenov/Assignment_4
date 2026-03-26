def evaluate_polynomial(poly_dict, x):
    poly_value = 0
    for degree, coefficient in poly_dict.items():
        poly_value += coefficient*(x**degree)
    return poly_value
def user_poly():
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
    return poly_dict
my_poly = {0: -10, 2: 3, 4: 1}
print(f'result for my_poly {evaluate_polynomial(my_poly, 2)}, {evaluate_polynomial(my_poly, -1.5)}')
polynomial_dict = user_poly()
x_value = float(input("Enter x value: "))
result = evaluate_polynomial(polynomial_dict, x_value)
print(result)