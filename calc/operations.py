import operator

operators = {
    "+": operator.add,
    "-": operator.sub, 
    "*": operator.mul, 
    "/": operator.truediv,
    
    }

def calculate(a, op, b):
    if op not in operators:
        raise ValueError("op not in op")
    if op in operators and b == 0:
        raise ZeroDivisionError()
    
    return operators[op](a, b)