try:
    print(10 + '5')
except:
    print('Something went wrong')

try:
    name = input('Enter your name:')
    year_born = int(input('Year you were born:'))
    age = 2026 - year_born
    print(f'You are {name}. And your age is {age}.')
except:
    print('Something went wrong')

try:
    name = input('Enter name:')
    year = input('Year you were born:')
    age = 2026 - int(year)
    print(f'your are {name}. And your age is {age}.')
except TypeError:
    print('Type error occured')
except ValueError:
    print('value error occured')
except ZeroDivisionError:
    print('Zero division error occured')
except Exception as e:
    print(e)
else:
    print('I usually run with the try block')
finally:
    print('I always run.')

try:
    name = input('Enter your name:')
    year_born = input('Year you born:')
    age = 2019 - int(year_born)
    print(f'You are {name}. And your age is {age}.')
except Exception as e:
    print(e)

#upacking
def sum_of_five_num(a,b,c,d,e):
    return a + b + c + d + e
lst = [1,2,3,4,5]
print(sum_of_five_num(*lst))

#unpack using range builtIn function

numbers = range(2,7)
print(list(numbers))
args = [2,7]
numbers = range(*args)
print(numbers)

#list or tuples are also unpacked like this:
countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fin, sw, nor, *rest = countries
print(fin, sw, nor, rest)   # Finland Sweden Norway ['Denmark', 'Iceland']
numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print(one, middle, last)      #  1 [2, 3, 4, 5, 6] 7

#packing

def sum_all(*args):
    s = 0
    for i in args:
        s += i
    return s
print(sum_all(1,2,3))
print(sum_all(1,2,3,4,5,6))

#packing dictionaies

def packing_person(**kwargs):
    #check the type of kwargs and it is a ddc type
    #peint(type(kwargs))
    #Printing dictionary items
    for key in kwargs:
        print(f"{key} = {kwargs[key]}")
    return kwargs
print(packing_person(name = 'praveen', country = 'finland', city = 'helsinki', age = '20'))

#Spreading in python

lst_one = [1, 2, 3]
lst_two = [4, 5, 6, 7]
lst = [0, *lst_one, *lst_two]
print(lst)          # [0, 1, 2, 3, 4, 5, 6, 7]
country_lst_one = ['Finland', 'Sweden', 'Norway']
country_lst_two = ['Denmark', 'Iceland']
nordic_countries = [*country_lst_one, *country_lst_two]
print(nordic_countries)  # ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']

#Enumerate
for index, item in enumerate([20, 30, 40]):
    print(index, item)

countries = ['finland', 'norway', 'india', 'denmark', 'iceland']
for index, i in enumerate(countries):
    if i == 'finland':
        print(f'The country is {i} has been found in {index}th index position')

#Zip
fruits = ['apple', 'banana', 'pinapple', 'mango']
vegies = ['Tomato', 'potato', 'onion', 'cabage']
fru_veg = []
for f, v in zip(fruits, vegies):
    fru_veg.append({'fruit':f, 'veg':v})

print(fru_veg)