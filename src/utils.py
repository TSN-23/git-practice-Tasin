def add(a,b):
    if type(a) and type(b) is not int:
        raise ValueError("Both arguments must be integers.")
    else:return a+b

def subtract(a,b):
    if type(a) and type(b) is not int:
        raise ValueError("Both arguments must be integers.")
    else:
     return a-b

def multiply(a,b):
    if type(a) and type(b) is not int:
        raise ValueError("Both arguments must be integers.")
    else:
        return a*b

def divide(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a/b
