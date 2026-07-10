#syntax
#declaring a function
def function_name():
    #code to be executed
    print("This is a function") 
#calling a function
function_name()

#function without parameters

def generate_full_name():
    first_name = "praveen"
    last_name = "kumar"
    full_name = first_name + " " + last_name
    print(full_name)
generate_full_name()

def greetings(name):
    message = name + ", welcome to 30 days of python programming"
    return message
print(greetings("praveen"))

def is_even (n):
    if n % 2 == 0:
        return True    # return stops further execution of the function, similar to break 
    return False
print(is_even(10)) # True
print(is_even(7)) # False

#returning a list 
def find_even_numbers(n):
    even_numbers = []
    for i in range(n+1):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers
print(find_even_numbers(10)) 

#Arbitrrary number of arguments
def sum_num(*args):
    total = 0
    for num in args:
        total += num
    return total
print(sum_num(1, 2, 3)) # 6

def generate_groups (team,*args):
    print(team)
    for i in args:
        print(i) 
generate_groups('Team-1','Asabeneh','Brook','David','Eyob')

def arbitrary_named_args(**args):
    print("I received an arbitrary number of arguments, totaling", len(args))
    print("They are provided as a dictionary in my function:", type(args))
    print("Let's print them:")
    for k, v in args.items():
        print(" * key:", k, "value:", v)
arbitrary_named_args(name = "Praveen", age = 25, country = "India")

#You can pass functions around as parameters
def square_number (n):
    return n ** n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27