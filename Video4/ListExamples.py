#List
courses=['History','Physics','Maths','Compsci']
print(courses)
print(len(courses))
print(courses[0])
print(courses[-1])
print(courses[0:2])
print(courses[:2])
print(courses[2:])
courses2=['Art','Education']
courses.insert(0,courses2)
print(courses)
courses.extend(courses2)
print(courses)
courses.remove(courses2)
print(courses)
courses.pop()
print(courses)
courses.reverse()
print(courses)
courses.sort()
print(courses)
nums=[1,5,4,2,3]
nums.sort()
print(nums)
courses.sort(reverse=True)
print(courses)
nums.sort(reverse=True)
print(nums)
sorted(courses)
print(courses)
Sorted_Courses=sorted(courses)
print(Sorted_Courses)
print(min(nums))
print(max(nums))
print(sum(nums))
print(courses.index('Compsci'))
print('Compsci' in courses)
print('Education' in courses)
#print(courses.index('Education'))
for item in courses:
  print(item)
for index,item in enumerate(courses):
  print(index,item)
for index,item in enumerate(courses,start=1):
  print(index,item) 
#Convert List to String
course_str='-'.join(courses)
print(course_str)
#Convert String to List
new_list=course_str.split('-')
print(new_list)

