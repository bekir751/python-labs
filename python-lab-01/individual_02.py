tens = int(input("Цифра десятков: "))
ones = int(input("Цифра единиц: "))
digit = int(input("Прибавляемая цифра: "))

units_sum = ones + digit
carry = units_sum // 10
result_ones = units_sum % 10
print(f"Цифра десятков суммы: {tens + carry}")
print(f"Цифра единиц суммы: {result_ones}")
