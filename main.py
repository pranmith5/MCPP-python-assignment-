#main.py
import mymath

print("1. Square")
print("2. Cube")
print("3. Even or Odd")

choice = int(input("Enter your choice: "))
num = int(input("Enter a number: "))

if choice == 1:
    print("Square:", mymath.square(num))

elif choice == 2:
    print("Cube:", mymath.cube(num))

elif choice == 3:
    print("Result:", mymath.even_odd(num))

else:
    print("Invalid choice")