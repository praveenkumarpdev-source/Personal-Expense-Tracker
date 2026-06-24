person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
if 'skills' in person:
    skills = person['skills']
    middle_skills = skills[len(skills)//2]
    print(middle_skills)
else:
    print('skills key is not found')

if person['is_married'] and person['country'] == 'Finland':
    print(f"{person['first_name']}, {person['last_name']} lives in {person['country']}. He is married.")