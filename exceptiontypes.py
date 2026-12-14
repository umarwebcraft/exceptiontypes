"""
Python Exception Types -  Separate Examples
----------------------------------------------
Each exception type has its own separate code example.
"""

# 1. ZeroDivisionError - dividing a number by zero
try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("1. ZeroDivisionError:", e)


# 2. ValueError - right type but unsuitable value
try:
    number = int("abc")
except ValueError as e:
    print("2. ValueError:", e)


# 3. TypeError - operation used on the wrong data type
try:
    print("Age: " + 25)
except TypeError as e:
    print("3. TypeError:", e)


# 4. IndexError - list index out of range

fruits = ["apple", "banana", "mango"]

try:
    print(fruits[5])
except IndexError as e:
    print("4. IndexError:", e)


# 5. KeyError - dictionary key does not exist

student = {"name": "Ali", "age": 20}

try:
    print(student["grade"])
except KeyError as e:
    print("5. KeyError: missing key", e)


# 6. NameError - variable name is not defined
try:
    print(total_marks) # type: ignore
except NameError as e:
    print("6. NameError:", e)


# 7. AttributeError - object has no such attribute or method
number = 10

try:
    number.append(5)
except AttributeError as e:
    print("7. AttributeError:", e)


# 8. FileNotFoundError - file or folder does not exist
try:
    with open("missing_file.txt") as f:
        print(f.read())
except FileNotFoundError as e:
    print("8. FileNotFoundError:", e)


# 9. ModuleNotFoundError - module being imported does not exist
try:
    import module_that_does_not_exist # type: ignore
except ModuleNotFoundError as e:
    print("9. ModuleNotFoundError:", e)


# 10. RecursionError - function calls itself too many times
def forever():
    return forever()


try:
    forever()
except RecursionError as e:
    print("10. RecursionError:", e)


# 11. AssertionError - an assert statement is False
age = -5

try:
    assert age >= 0, "Age cannot be negative"
except AssertionError as e:
    print("11. AssertionError:", e)

# 12. User-defined (custom) exception
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Balance {balance} is less than withdrawal {amount}")


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
    return balance - amount


try:
    withdraw(500, 1000)
except InsufficientBalanceError as e:
    print("12. InsufficientBalanceError:", e)


#  try / except / else / finally
#   else    -> runs only if no exception happened
#   finally -> always runs
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Bonus: cannot divide by zero")
else:
    print("Bonus: success, result =", result)
finally:
    print("Bonus: finished")