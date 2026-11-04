print("=== Multiplication Table Generator ===")

try:
    number = int(input("Enter a number to see it's multiplication table: "))

    print(f"\nMultiplication Table for {number}:")

    for i in range(1, 11):
        result = number * i
        print(f"{number} x {i} = {result}")

    print("\nLoop Finished Succesfully!")

except ValueError:
    print("\n[Error] Invalid input! Please enter your number without letters.")

input("\nPress Enter to Exit...")