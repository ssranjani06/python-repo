list1=['History','Maths','Physics','Compsci']
list2=list1
print(list1)
print(list2)
list1[0]='Art'
print(list1)
print(list2)
#Both list1 and list2 value changes. Lists are mutable

tuple1=('History','Maths','Physics','Compsci')
tuple2=tuple1
print(tuple1)
print(tuple2)
tuple1[0]='Art'
print(tuple1)
print(tuple2)
#Tuple is Immutable TypeError: 'tuple' object does not support item assignment