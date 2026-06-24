#[new_value for item in collection]
# syntax
#[expression for i in iterable if condition]
#one way
language = 'python'
lst = list(language)
print(type(lst))
print(lst)

#second way: list comprehension
lst = [i for i in language]
print(type(lst))
print(lst)

#example 2
#generatingn numbers

numbers = [i for i in range(11)]
print(numbers)

#mathermatical operation during iteration
squares = [i ** i for i in range(11)]
print(squares)

#list of tuples
numbers = [(i,i * i) for i in range(11)]
print(numbers)

#lambda function
func = lambda a,b: a * b
print(func(2,3))

#using lambda inside function

def power(x):
    return lambda a: a ** x

cube = power(3)(2)
print(cube)
print(power(3)(2))