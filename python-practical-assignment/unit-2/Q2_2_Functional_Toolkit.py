
# Q2.2 Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])

def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)
    
def greet(name="Student"):
    print("Hello", name)


def student(name, age):
    print("Name:", name)
    print("Age:", age)

def count_operation():
    global operations
    operations += 1
    print("Total operations:", operations)

while True:
    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Function Arguments")
    print("6. Data Pipeline")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        print("Fibonacci:", end=" ")

        for i in range(n):
            print(fibonacci(i), end=" ")

        count_operation()

    elif choice == "2":
        n = int(input("Enter number: "))

        if n < 0:
            print("Negative number not allowed.")
            continue

        print("Factorial:", factorial(n))
        count_operation()

    elif choice == "3":
        numbers = list(map(int, input("Enter numbers separated by space: ").split()))

        print("List Sum:", recursive_sum(numbers))
        count_operation()

    elif choice == "4":
        arr = sorted(list(map(int, input("Enter numbers: ").split())))
        key = int(input("Enter search value: "))

        result = binary_search(arr, key, 0, len(arr) - 1)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

        count_operation()

    elif choice == "5":
        greet()
        greet("Rahul")
        student(age=20, name="Priya")
        count_operation()

    elif choice == "6":
        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, clean))

        # Square even numbers
        squared = list(map(lambda x: x ** 2, even))

        # Apply 10% discount
        discounted = list(map(lambda x: x * 0.9, squared))

        print("Original List:", numbers)
        print("Clean List:", clean)
        print("Even Numbers:", even)
        print("Squared Values:", squared)
        print("Discounted Values:", discounted)

        count_operation()

    elif choice == "7":
        print("Program ended!")
        break

    else:
        print("Invalid choice!")
