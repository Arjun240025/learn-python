# ============================
# PROGRAM 1 - General Exception
# ============================

print("===== PROGRAM 1 =====")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Sum =", a + b)

except Exception:
    print("Exception handled")


# ==========================================
# PROGRAM 2 - General Exception with Message
# ==========================================

print("\n===== PROGRAM 2 =====")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Sum =", a + b)

except Exception as e:
    print("Exception handled:", e)


# ===========================
# PROGRAM 3 - TypeError
# ===========================

print("\n===== PROGRAM 3 =====")

try:
    a = input("Enter first value: ")
    b = input("Enter second value: ")

    # Strings cannot be divided.
    print(a / b)

except Exception as e:
    print("Exception handled:", e)


# ===========================
# PROGRAM 4 - ValueError
# ===========================

print("\n===== PROGRAM 4 =====")

try:
    # Entering alphabets instead of numbers causes ValueError.
    a = int(input("Enter an integer: "))

except ValueError as e:
    print("Value Error:", e)


# ======================================
# PROGRAM 5 - Multiple Exception Handling
# ======================================

print("\n===== PROGRAM 5 =====")

try:
    # Wrong input (like abc) causes ValueError.
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = input("Enter c: ")

    # String divided by integer causes TypeError.
    print(c / a)

    # This line is never executed if the above line throws an exception.
    # If the above line is commented, this causes NameError.
    print(d)

except NameError as e:
    print("Name Error:", e)

except ValueError as e:
    print("Value Error:", e)

except TypeError as e:
    print("Type Error:", e)

except Exception as e:
    print("Something went wrong:", e)