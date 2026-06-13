## Write a Python script that converts temperatures (celsius to fahrenheit)

kel = 273
cel = float(input("Celcius : "))

fahrenheit = cel * (9/5) + 32
kelvin = cel + kel

print(f"{cel} degree Celsius is {fahrenheit} degree Fahrenheit")
print(f"{cel} degree Celsius is {kelvin} degree Kelvin")