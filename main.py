unit = input("Is the temperature in Celsius or Fahrenheit? (C/F): ")
temperature = float(input("Enter the temperature: "))

if unit == "C":
    temp = round((temperature * 9) / 5 + 32 , 2)
    print(f"The temperature in Fahrenheit is: {temp}°F")
elif unit == "F":
    celsius = round((temperature - 32) * 5/9 , 2)
    print(f"The temperature in Celsius is: {celsius}°C")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")  