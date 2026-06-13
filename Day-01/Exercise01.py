## Write a Python script that converts temperatures

cel = float(input("Celcius : "))

fahrenheit = cel * (9/5) + 32
kelvin = cel + 273

print(f"{cel} degree Celsius is {fahrenheit} degree Fahrenheit")
print(f"{cel} degree Celsius is {kelvin} degree Kelvin")