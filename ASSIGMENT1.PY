#printing the lectures name and surname 
print("My name is Lucia Letlonkane")


#printing the sum of two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum_result = num1 + num2
print(f"The sum of {num1} and {num2} is {sum_result}")



#asking the user for a number and calculating its square root using the math module
import math
number = float(input("Enter a number: "))
sqrt_result = math.sqrt(number)
print(f"The square root of {number} is {sqrt_result}")


#asking the user for the base and height of a triangle and calculating its area
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
area = 0.5 * base * height
print(f"The area of the triangle is {area}")


#asking the user for two numbers and swapping their values without using a temporary variable
a = input("Enter value for A: ")
b = input("Enter value for B: ")
a, b = b, a
print(f"After swapping: A = {a}, B = {b}")