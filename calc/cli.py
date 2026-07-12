import os
import sys
from calc.parser import parse
from calc.operations import calculate


def main():
    while True:
        user_input = input(">>>")
        if user_input == "exit":
            break
        a, op, b = parse(user_input)
        result = calculate(a, op, b)
        print(result)