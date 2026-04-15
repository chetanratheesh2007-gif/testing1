def list_analyzer(numbers):
    result={
        "sum of elements": sum(numbers),
        "maximum value": max(numbers),
        "minimum value": min(numbers),
        "average value": sum(numbers)/ len(numbers)
        
    }
    return result
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(list_analyzer(numbers))
