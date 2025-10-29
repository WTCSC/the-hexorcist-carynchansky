# **Hexorcist — Universal Base Converter**
Main concept - Convert a number from any base (2–36) to any other base (2–36) — without using Python’s built-in conversion functions.

## Project Overview

**hexorcist.py** is a universal base converter that translates numbers between any two bases (from binary to base-36).

This program simulates how base conversions work under the hood, without using shortcuts like:

* bin()

* hex()

* oct()

* int(string, base)

* format()

Instead, it uses loops, math, and string indexing to manually build conversions — an excellent exercise in algorithmic thinking.

## How It Works

The program performs conversion in two steps:

1. To-Decimal Conversion
    
    Converts the original number (in its given base) into base-10 (decimal).

    Example:
    
    "C7" in base 16 → 199 in base 10

    Formula:
        
        total_value += char_value × (original_base ** position)

2. From-Decimal Conversion

    Converts the decimal number into the target base using the remainder method.

    Example:

    199 in base 10 → "C7" in base 16

    Steps:

    Find remainder: 199 % 16 = 7

    Find leftover: 199 // 16 = 12

    Next remainder: 12 % 16 = 12 → 'C'

    Combine digits in reverse order

## Important:

Each new digit must be prepended, not appended:
    
    result_string = char_to_add + result_string

This ensures the final result is in the correct order.

## Key Functions

**to_decimal(number_string, original_base)**

Converts a number from its given base into decimal.

Uses positional notation and iterates right-to-left.

**from_decimal(decimal_number, target_base)**

Converts a decimal integer into the target base using division and remainders.

## How to Run

Run the script directly in your terminal:

    python3 hexorcist.py

## Supported Characters

Digits are encoded using:

    0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ

So:

* A = 10

* B = 11

* Z = 35