
from tools.calculator import calculator

expressions = [
    "10 + 20",
    "100 - 50",
    "10 * 5",
    "100 / 4",
    "2 ** 3",
    "10 % 3",
    "(750 - 500) / 500 * 100",
    "-10 + 20"
]

for expression in expressions:
    result = calculator(expression)
    print(f"{expression} = {result}")
