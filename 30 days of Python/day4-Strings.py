greeting = 'Hello, World!'
print(greeting[::-1]) # !dlroW ,olleH

language = 'Python'
pto = language[0:6:2] #
print(pto) # Pto

challenge = 'thirty\tday\tof\tpython'
print(challenge.expandtabs())
print(challenge.expandtabs(12))

#Excercise

a = 'Thirty'
b = 'Days'
c = 'Of'
d = 'Python'
print(a + ' ' + b + ' ' + c + ' ' + d)
print('coding' + ' ' + 'for' + ' ' + 'all')
company = 'Coding For All'
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company[0:6])
print(company.index('Coding'))
print(company.replace('Coding', 'Python'))
print(company.replace('All', 'Everyone'))
print(company.split())
companies = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(', '))
print(company[0])
print(len(company) - 1)
print(company[10])