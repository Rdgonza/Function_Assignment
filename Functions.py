import math
# function for area of a circle
def area_of_circle(pi, radius):
    return pi * (radius ** 2)
# Tax function
def total_due(money, tax_rate):
    return money + (money * tax_rate)
# fahrenheit to celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * (5/9)
#####################################################################
radius = float(input("Enter the radius of the circle my good sir: "))
circle_area = area_of_circle(math.pi, radius)
print(f"Area of the circle is:{circle_area:.2f}")

print()

money = float(input("Put the money in the bag!!: "))
tax_rate = float(input("Enter Uncle Sam's cut (tax rate as decimal)"))
total = total_due(money, tax_rate)
print (f"Total due: {total:.2f}")

print()

fahrenheit = float(input("Enter the temperature like a true AMERICAN!! (Bald eagle sounds): "))
celsius = fahrenheit_to_celsius(fahrenheit)
print(f"Temperature in Celsius: {celsius:.5f}")
# Please dont deduct for my nonsense prints I almost pulled my hair out doing this... humor is all I have left#