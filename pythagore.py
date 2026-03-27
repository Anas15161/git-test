import math

def pythagore(a, b):
    # Ensure inputs are numbers (int or float)
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Inputs must be int or float"
    return math.sqrt(a**2 + b**2)