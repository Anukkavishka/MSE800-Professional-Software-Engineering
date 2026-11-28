#temperature converter from Fahrenheit to Celsius

temperature_input = input("Enter temperature in Fahrenheit or Celsius (e.g:- F32 or C0): ")

if temperature_input.startswith("F"):
    fahrenheit = float(temperature_input[1:])
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")
elif temperature_input.startswith("C"):
    celsius = float(temperature_input[1:])
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")
else:
    print("Invalid input. Please enter temperature with the correct prefix 'F' or 'C'.")
    
