def calculator(a, b):
    ans = {
        "addition": a + b,
        "subtraction": a - b,
        "multiplication": a * b,
        "division": a/b
    }
    return ans
print(calculator(10,5))