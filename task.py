import sympy as sp
from math import factorial

x, y = sp.symbols('x y')

# Take input
equation = input("Enter dy/dx = ")
f = sp.sympify(equation, locals={
    'x': x, 'y': y,
    'sin': sp.sin, 'cos': sp.cos,
    'tan': sp.tan, 'exp': sp.exp,
    'log': sp.log, 'sqrt': sp.sqrt
})
x0 = float(input("Enter initial x: "))
y0 = float(input("Enter initial y: "))
dp = int(input("Enter decimal places: "))
n = int(input("Enter number of higher derivatives: "))
xt = float(input("Enter the point to calculate y: "))

# Calculate higher derivatives
derivatives = []
current = f
print("\nSTEP 1: HIGHER ORDER DERIVATIVES")
for i in range(1, n + 1):
    current = sp.simplify(current)
    derivatives.append(current)
    value = float(current.subs({x: x0, y: y0}))
    print(f"\ny^({i}) = {current}")
    print(f"Value = {value:.{dp}f}")
    current = sp.diff(current, x) + sp.diff(current, y) * f

# Display Taylor series
print("\nSTEP 2: TAYLOR SERIES")
series = f"y(x) = {y0:.{dp}f}"
values = [
    float(expr.subs({x: x0, y: y0}))
    for expr in derivatives
]

for i, value in enumerate(values, start=1):
    series += f" + ({value:.{dp}f})*(x - {x0})^{i}/{i}!"
print(series)

# Calculate final result
result = y0
for i, value in enumerate(values, start=1):
    result += value * (xt - x0)**i / factorial(i)

print("\nSTEP 3: FINAL RESULT")
print(f"y({xt}) = {result:.{dp}f}")