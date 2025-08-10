def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)

def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)

def display_menu():
    """Display the conversion options menu"""
    print("\n=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Celsius to Kelvin")
    print("3. Fahrenheit to Celsius")
    print("4. Fahrenheit to Kelvin")
    print("5. Kelvin to Celsius")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")
    print("=" * 30)

def get_temperature_input():
    """Get temperature value from user with error handling"""
    while True:
        try:
            temp = float(input("Enter temperature value: "))
            return temp
        except ValueError:
            print("Please enter a valid number!")

def validate_kelvin(kelvin):
    """Validate that Kelvin temperature is not below absolute zero"""
    if kelvin < 0:
        print("Warning: Temperature below absolute zero (0 K) is not physically possible!")
        return False
    return True

def validate_celsius(celsius):
    """Validate that Celsius temperature is not below absolute zero"""
    if celsius < -273.15:
        print("Warning: Temperature below absolute zero (-273.15°C) is not physically possible!")
        return False
    return True

def validate_fahrenheit(fahrenheit):
    """Validate that Fahrenheit temperature is not below absolute zero"""
    if fahrenheit < -459.67:
        print("Warning: Temperature below absolute zero (-459.67°F) is not physically possible!")
        return False
    return True

def main():
    """Main program loop"""
    print("Welcome to the Temperature Converter!")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("Choose an option (1-7): "))
        except ValueError:
            print("Please enter a valid number between 1-7!")
            continue
        
        if choice == 7:
            print("Thank you for using the Temperature Converter!")
            break
        elif choice == 1:
            # Celsius to Fahrenheit
            temp = get_temperature_input()
            if validate_celsius(temp):
                result = celsius_to_fahrenheit(temp)
                print(f"{temp}°C = {result:.2f}°F")
        elif choice == 2:
            # Celsius to Kelvin
            temp = get_temperature_input()
            if validate_celsius(temp):
                result = celsius_to_kelvin(temp)
                print(f"{temp}°C = {result:.2f}K")
        elif choice == 3:
            # Fahrenheit to Celsius
            temp = get_temperature_input()
            if validate_fahrenheit(temp):
                result = fahrenheit_to_celsius(temp)
                print(f"{temp}°F = {result:.2f}°C")
        elif choice == 4:
            # Fahrenheit to Kelvin
            temp = get_temperature_input()
            if validate_fahrenheit(temp):
                result = fahrenheit_to_kelvin(temp)
                print(f"{temp}°F = {result:.2f}K")
        elif choice == 5:
            # Kelvin to Celsius
            temp = get_temperature_input()
            if validate_kelvin(temp):
                result = kelvin_to_celsius(temp)
                print(f"{temp}K = {result:.2f}°C")
        elif choice == 6:
            # Kelvin to Fahrenheit
            temp = get_temperature_input()
            if validate_kelvin(temp):
                result = kelvin_to_fahrenheit(temp)
                print(f"{temp}K = {result:.2f}°F")
        else:
            print("Invalid choice! Please select a number between 1-7.")

if __name__ == "__main__":
    main()