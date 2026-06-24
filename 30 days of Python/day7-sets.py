se = set()
se = {'Python', 'Django', 'JavaScript', 'React'}
print(se)
len = len(se)
print(len)
print ('HTML' in se)
se.add('HTML')
print(se)
se.update(['CSS', 'Bootstrap'])
print(se)
se.remove('Python')
print(se)
se.pop() #removes a random element from the set
print(se)
se.clear() #removes all the elements from the set
print(se)
del se #deletes the set completely

lst = ['Python', 'Django', 'JavaScript', 'React']
se = set(lst)
print(se)

fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables)) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}
# or using this : print(fruits | vegetables)

# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item2'}
st1.intersection(st2) # {'item3', 'item2'}
# or using thia : st1 & st2

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, because it is a super set
whole_numbers.issuperset(even_numbers) # True

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False
python.difference(dragon)     # {'p', 'y', 't', 'h'}
dragon.difference(python)     # {'d', 'r', 'a', 'g

even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
even_numbers.isdisjoint(odd_numbers) # True, because no common item

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.isdisjoint(dragon)  # False, there are common items {'o', 'n'}