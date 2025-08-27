#простой калькулятор 2.0

import sys
import time
from time import sleep

name = "простой калькулятор 2.0"

def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    return a / b
def end(a, b):
    print(f"Завершение работы {name}..")
    sleep(2)
    exit()
while True:
    c, d = map(int, input("ab>").split())
    
    operations = {
    '1': add,
    '2': sub,
    '3': mul,
    '4': div,
    '5': end
    }
    select = input("Выберите действие:\n1  - сложение\n2 - вычитание\n3 - умножение\n4 - деление\n5 - завершение работы\nselect>")
    if select in operations:
        result = operations[select](c,d)
        print(result)
    else:
        print(f"Неверный ввод данных в строке ({select}) - пожалуйста используйте 1,2,3,4 или 5 в следующий раз\n")