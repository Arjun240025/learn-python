e_count = 0
o_count = 0

print("Even numbers:")
for i in range(1, 11):
    if i % 2 == 0:
        e_count += 1
        print(i)

print("Odd numbers:")
for i in range(1, 11):
    if i % 2 != 0:
        o_count += 1
        print(i)

print("even:", e_count)
print("odd:", o_count)