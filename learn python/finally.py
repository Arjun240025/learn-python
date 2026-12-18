try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

except ValueError as e:
    print("Value Error:", e)

except Exception:
    print("Something went wrong")

finally:
    print("Done")#executed no matter what happens