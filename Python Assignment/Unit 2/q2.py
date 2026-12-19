
# Unit 2 - Q2
# Functional Data Pipeline & Recursive Toolkit

operations = 0

# Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Recursive Fibonacci
def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

# Default and Keyword Arguments
def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)

# Global Variable
def count_operation():
    global operations
    operations += 1

while True:
    print("\n1. Factorial")
    print("2. Fibonacci")
    print("3. Recursive List Sum")
    print("4. Default and Keyword Arguments")
    print("5. Map, Filter and Lambda")
    print("0. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))
        count_operation()

    elif choice == 2:
        n = int(input("Enter position: "))
        print("Fibonacci:", fibonacci(n))
        count_operation()

    elif choice == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(lst))
        count_operation()

    elif choice == 4:
        student("Riya")
        student("Aman", course="Java")
        count_operation()
        print("Total operations:", operations)

    elif choice == 5:
        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        positive = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, positive))

        # Square numbers
        result = list(map(lambda x: x ** 2, even))

        print("Original:", numbers)
        print("Positive:", positive)
        print("Even Numbers:", even)
        print("Squared Numbers:", result)

        count_operation()

    elif choice == 0:
        print("Program Ended")
        print("Total Operations:", operations)
        break

    else:
        print("Invalid Choice")
