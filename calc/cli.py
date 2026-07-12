import os
import sys
from calc.parser import parse
from calc.operations import calculate


def main():
    while True:
        user_input = input(">>> ")
        if user_input == "exit":
            break
        if user_input == "":
            continue
        try:
            a, op, b = parse(user_input)
            result = calculate(a, op, b)
            print(result)
        except ValueError as e:
            print("Value Error", e)
        except ZeroDivisionError as e:
            print("Zero error", e)