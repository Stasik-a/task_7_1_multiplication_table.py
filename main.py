print("ТАБЛИЦЯ МНОЖЕННЯ")
print("    ", end="")

for column in range(1, 11):
    print(f"{column:4}", end="")

print()
print("-" * 44)

for row in range(1, 11):
    print(f"{row:3} |", end="")

    # Інваріант: перед кожною ітерацією
    # вже виведені всі добутки попередніх стовпців.
    for column in range(1, 11):
        product = row * column
        print(f"{product:4}", end="")

    print()