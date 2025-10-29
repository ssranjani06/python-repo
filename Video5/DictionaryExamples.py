student={'name':'Ranjani','age':25,'courses':['Physics','Math','Art']}
print(student)
print(student['name'])
print(student.get('phone'))
print(student.get('phone','Not Found'))
student['phone']='555-555'
print(student)
age=student.pop('age')
print(student)
print(age)
#Loop through Dictionaries
print(student.keys())
print(student.values())
print(student.items())
for key,values in student.items():
    print(key,values)