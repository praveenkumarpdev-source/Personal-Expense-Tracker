#function as parameter
def sum_numbers(nums):
    return sum(nums)

def higher_order_function(f, lst):
    return f(lst)

print(higher_order_function(sum_numbers, [1, 2, 3, 4, 5]))
 
#function as return value
def square(x):
    return x ** 2

def cube(x):
    return x ** 3

def absolute(x):
    if x >= 0:
        return x
    else:
        return -x
    
def higher_order_function2(type):
    if type == 'square':
        return square
    elif type == 'cube':
        return cube
    elif type == 'absolute':
        return absolute
    else:
        raise ValueError("Invalid operation")
    
print(higher_order_function2('square')(3))  # Output: 9
print(higher_order_function2('cube')(3))    # Output: 27
print(higher_order_function2('absolute')(-3))  # Output: 3

#python closure

def add_ten():
    ten = 10
    def add(num):
        return num + ten
    return add

closure_result = add_ten()
print(closure_result(5))
print(closure_result(10))   

#python decorator

'''This decorator function is a higher order function
that takes a function as a parameter'''
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper
@uppercase_decorator
def greeting():
    return 'Welcome to Python'
print(greeting())   # WELCOME TO PYTHON

#applying multipole decorators to a single function

'''These decorator funcions are higher order functions
that take functions as parameters'''

#First decorator
def upprcase_decorator(function):
    def wrapper():
        fun = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper

#second decorator

def split_string_decoraator(function):
    def wrapper():
        func = function()
        splitted_string = func.split()
        return splitted_string
    return wrapper

#Decorastors will be executed from bottom to top

@split_string_decoraator
@uppercase_decorator
def greeting():
    return 'Welcom to Python'
print(greeting())

#Accepting parameters in decorator functions

def decorator_with_parameters(function):
    def warapper_accepting_parameters(para1, para2, para3):
        function(para1, para2, para3)
        print("I live in {}".format(para3))
    return warapper_accepting_parameters

@decorator_with_parameters
def print_full_name(first_name, last_name, country):
    print("I am {} {}. I love toteach.".format(first_name, last_name))

print_full_name('Asabeneh', 'Yetaeh', 'Finland')

#python map function
#syntax
#map(function, iterable)

numbers = [1, 2, 3, 4, 5] # iterable
def square(x):
    return x ** 2
numbers_squared = map(square, numbers)
print(list(numbers_squared))    # [1, 4, 9, 16, 25]

# Lets apply it with a lambda function
numbers_squared = map(lambda x : x ** 2, numbers)
print(list(numbers_squared))    # [1, 4, 9, 16, 25]

#python filter function
# Lets filter only even nubers
numbers = [1, 2, 3, 4, 5]  # iterable


def is_even(num):
    if num % 2 == 0:
        return True
    return False

even_numbers = filter(is_even, numbers)
print(list(even_numbers))       # [2, 4]

#python reduce functions

from functools import reduce
numbers_str= ['1', '2', '3', '4', '5']
def add_two_nums(x , y):
    return int(x) + int(y)

total = reduce(add_two_nums, numbers_str)
print(total)