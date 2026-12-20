
# Q2.3 Fault-Tolerant Scientific Calculator & Logger

import math
from datetime import datetime

total_operations = 0
history = []

class NegativeSqrtError(Exception):
    pass

def calculator():

    global total_operations

    while True:

        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("11. View History")
        print("12. Exit")

        choice = input("Enter your choice: ")

        if choice == "12":
            print("Calculator Closed!")
            break

        try:

            if choice in ["1", "2", "3", "4", "5"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    result = a + b
                    operation = "Addition"

                elif choice == "2":
                    result = a - b
                    operation = "Subtraction"

                elif choice == "3":
                    result = a * b
                    operation = "Multiplication"

                elif choice == "4":
                    result = a / b
                    operation = "Division"

                elif choice == "5":
                    result = math.pow(a, b)
                    operation = "Power"

            elif choice == "6":
                a = float(input("Enter number: "))

                if a < 0:
                    raise NegativeSqrtError(
                        "Square root of negative number is not allowed!"
                    )

                result = math.sqrt(a)
                operation = "Square Root"

            elif choice == "7":
                a = float(input("Enter number: "))

                result = math.log(a)
                operation = "Logarithm"

            elif choice in ["8", "9", "10"]:
                a = float(input("Enter angle in degrees: "))

                radians = math.radians(a)

                if choice == "8":
                    result = math.sin(radians)
                    operation = "Sine"

                elif choice == "9":
                    result = math.cos(radians)
                    operation = "Cosine"

                else:
                    result = math.tan(radians)
                    operation = "Tangent"

            elif choice == "11":
                print("\n===== CALCULATION HISTORY =====")

                for item in history:
                    print(item)

                continue

            else:
                print("Invalid choice!")
                continue

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except ValueError:
            print("Error: Please enter valid numeric input!")

        except OverflowError:
            print("Error: Number is too large!")

        except NegativeSqrtError as e:
            print("Error:", e)

        except (TypeError, ArithmeticError) as e:
            print("Calculation Error:", e)

        except Exception as e:
            print("Unexpected Error:", e)

        else:
            total_operations += 1

            print("Operation:", operation)
            print("Result:", round(result, 4))

            
            record = {
                "operation": operation,
                "result": result,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            history.append(record)

        finally:
            print("Audit Status: Calculation attempt completed.")



calculator()

print("\n===== FINAL AUDIT REPORT =====")
print("Total Valid Operations:", total_operations)
print("Total History Records:", len(history))

print("\nCalculation History:")

for item in history:
    print(item)

print("\nProgram Execution Completed!")
