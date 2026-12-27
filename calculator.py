"""Interactive Calculator and Converter (command line)."""
import math

# Conversion factors, kept in one place
FACTORS = {"km_to_miles": 0.621371, "kg_to_pounds": 2.20462}

# Value of 1 unit in Indian rupees (RBI reference rates, 18 Dec 2026).
# These are fixed, so update them when rates change.
RATES_IN_INR = {"INR": 1.0, "USD": 92.3659, "EUR": 99.2022, "GBP": 118.3457}


# Keep asking until the user types a valid number
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if math.isfinite(number):  # rejects "nan" and "inf"
                return number
        except ValueError:
            pass
        print("Please enter a number, for example 12 or 3.5.")


# Keep asking until the user types a supported currency
def read_currency(prompt):
    while True:
        code = input(prompt).strip().upper()
        if code in RATES_IN_INR:
            return code
        print("Choose one of:", ", ".join(RATES_IN_INR))


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


# Returns None when dividing by zero
def divide(a, b):
    if b == 0:
        return None
    return a / b


def km_to_miles(km):
    return km * FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def kg_to_pounds(kg):
    return kg * FACTORS["kg_to_pounds"]


# Convert through rupees: source -> INR -> target
def convert_currency(amount, source, target):
    return amount * RATES_IN_INR[source] / RATES_IN_INR[target]


# Ask for two numbers and run the chosen operation
def run_arithmetic(choice):
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
    a = read_number("First number: ")
    b = read_number("Second number: ")
    result = operations[choice](a, b)
    if result is None:
        print("Cannot divide by zero.")
    else:
        print(f"Result: {result:g}")


def run_unit_conversion():
    print("a) km to miles  b) Celsius to Fahrenheit  c) kg to pounds")
    options = {
        "a": (km_to_miles, "Kilometres: ", "miles"),
        "b": (celsius_to_fahrenheit, "Celsius: ", "F"),
        "c": (kg_to_pounds, "Kilograms: ", "pounds"),
    }
    choice = input("Choose a, b or c: ").strip().lower()
    while choice not in options:
        choice = input("Please type a, b or c: ").strip().lower()
    function, prompt, unit = options[choice]
    print(f"Result: {function(read_number(prompt)):.2f} {unit}")


def run_currency_conversion():
    print("Currencies:", ", ".join(RATES_IN_INR))
    source = read_currency("From: ")
    target = read_currency("To: ")
    amount = read_number("Amount: ")
    while amount < 0:
        amount = read_number("Amount cannot be negative. Amount: ")
    result = convert_currency(amount, source, target)
    print(f"{amount:.2f} {source} = {result:.2f} {target}")


def main():
    while True:
        print("\n1) Add  2) Subtract  3) Multiply  4) Divide")
        print("5) Convert units  6) Convert currency  7) Quit")
        choice = input("Choose an option: ").strip()
        if choice in ("1", "2", "3", "4"):
            run_arithmetic(choice)
        elif choice == "5":
            run_unit_conversion()
        elif choice == "6":
            run_currency_conversion()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Please pick a number from 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
