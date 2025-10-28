def to_decimal(number_string, original_base):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    number_string = number_string.upper()
    total_value = 0
    power = 0

    for char in number_string[::-1]:
        char_value = digits.index(char)
        total_value += char_value * (original_base ** power)
        power += 1

    return total_value


def from_decimal(decimal_number, target_base):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if decimal_number == 0:
        return "0"

    result_string = ""
    while decimal_number > 0:
        remainder = decimal_number % target_base
        char_to_add = digits[remainder]
        result_string = char_to_add + result_string  
        decimal_number = decimal_number // target_base

    return result_string



def main():
    print("Welcome to Hexorcist — The Universal Base Converter (2–36)")
    number = input("Enter your number: ").strip()
    from_base = int(input("Enter the base of that number (2–36): "))
    to_base = int(input("Enter the base to convert to (2–36): "))

    decimal_value = to_decimal(number, from_base)

    converted = from_decimal(decimal_value, to_base)

    print(f"\n{number} (base {from_base}) = {converted} (base {to_base})")


if __name__ == "__main__":
    main()
