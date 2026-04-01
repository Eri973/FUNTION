def greet():
    print("Hello, welcome to the program!")

def add(a, b):
    result = a + b
    print("Sum:", result)

def multiply(a, b):
    result = a * b
    print("Product:", result)

def check_even_odd(number):
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")

def farewell():
    print("Thank you for using this program!")

greet()
add(5, 3)
multiply(4, 2)
check_even_odd(7)
farewell()