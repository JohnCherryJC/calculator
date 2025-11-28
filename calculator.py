# SimpleCalculator v1.0.0
# Автор: YourName
# Простая программа-калькулятор для базовых операций

def add(a, b):
    """Сложение двух чисел"""
    return a + b

def subtract(a, b):
    """Вычитание двух чисел"""
    return a - b

def multiply(a, b):
    """Умножение двух чисел"""
    return a * b

def divide(a, b):
    """Деление двух чисел"""
    if b == 0:
        raise ValueError("На ноль делить нельзя!")
    return a / b