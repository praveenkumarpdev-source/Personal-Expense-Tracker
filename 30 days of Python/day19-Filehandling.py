#"r" - Read - Default value. Opens a file for reading, it returns an error if the file does not exist
#"a" - Append - Opens a file for appending, creates the file if it does not exist
#"w" - Write - Opens a file for writing, creates the file if it does not exist
#"x" - Create - Creates the specified file, returns an error if the file exists
#"t" - Text - Default value. Text mode
#"b" - Binary - Binary mode (e.g. images)

f = open('D:\selfintro.txt')
txt = f.read().splitlines()
print(type(txt))
print(txt)
f.close()

#readline()
rline = open('D:\selfintro.txt')
lines = rline.readline()
print(type(lines))
print(lines)
f.close()

#Opening file for Writing and Updating
with open('D:\selfintro.txt', 'a') as f:
    f.write('This text has to be appened at the end')
    print(f)

#Deleting files
import os
if os.path.exists('D:\.filerem.txt'):
    os.remove('D:\.filerem.txt')
    print('\nFile is deleted')
else:
    print('File does not exist')

#File with JSON Extension

import json
person_dct = {"name":"Praveen",
              "country":"India",
              "city":"Villupuram",
              "skils":["Python", "React", "Javascript"]
              }
#JSON: A string form a dictionary
person_json = "{'name': 'Praveen', 'country': 'India', 'city': 'Villupuram', 'skils': ['Python', 'React', 'Javascript']}"

#Use three quoates and make it multiple line to make it more readable
person_json1 = '''{"name":"Praveen",
              "country":"India",
              "city":"Villupuram",
              "skils":["Python", "React", "Javascript"]
              }'''
#changing JSON to dictionary
person_dct = json.loads(person_json1)
print(type(person_dct))
print(person_dct)
print(person_dct['name'])

#Changing Dictionary to JSON
person_json = json.dumps(person_json, indent=4)
print(type(person_json))
print(person_json)

#Saving a JSON file

import json
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}
with open(r'D:/files/json_example', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)