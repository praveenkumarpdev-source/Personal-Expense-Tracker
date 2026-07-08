
#Object Default methods
class Person:
    def __init__(self, first_name='praveen', last_name='kumar', age=25, country='india', city='new delhi'):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.country = country
        self.city = city
        self.skills = []

    def person_info(self):
        return f"{self.first_name} {self.last_name} is {self.age} years old. He lives in {self.city}, {self.country}."

    def add_skill(self, skill):
            self.skills.append(skill)

p1 = Person()
print(p1.person_info())
p1.add_skill('Python')
p1.add_skill('JavaScript')
p1.add_skill('HTML')
p2 = Person('John', 'Doe', 30, 'USA', 'New York')
print(p2.person_info())
print(p1.skills)
print(p2.skills)

#Inheritance
class Student(Person):
    def __init__(self, first_name ='Lakshan', last_name='Shiva', age='9', country='India', city='Bangalore',gender='Male'):
        self.gender = gender
        super().__init__(first_name, last_name, age, country, city)
    def person_info(self):
        gender = 'He' if self.gender == 'Male' else 'She'
        return f"{self.first_name} {self.last_name} is {self.age} years old. {gender} lives in {self.city}, {self.country}."

s1 = Student('Alice', 'Smith', 22, 'Canada', 'Toronto', 'Female')
s2 = Student('Bob', 'Johnson', 24, 'UK', 'London', 'Male')
print(s1.person_info())
s1.add_skill('Python')
s1.add_skill('Data Analysis')
print(s1.skills)

print(s2.person_info())
s2.add_skill('Java')
s2.add_skill('Web Development')
print(s2.skills)