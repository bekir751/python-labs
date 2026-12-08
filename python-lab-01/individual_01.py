from math import sqrt


a = float(input("a: "))
b = float(input("b: "))
arithmetic_mean = (abs(a) + abs(b)) / 2
geometric_mean = sqrt(abs(a) * abs(b))

print(f"Среднее арифметическое модулей: {arithmetic_mean:.2f}")
print(f"Среднее геометрическое модулей: {geometric_mean:.2f}")
