language='python'

if(language=='python'):
    print('Language is Python')
elif(language=='Java'):
    print('Language is Java')
else:
    print('No Match')

a=[1,2,3]
b=[1,2,3]
print(a==b)
print(a is b)
print(id(a))
print(id(b))
c=[1,2,3]
d=c
print(c==d)
print(c is d)
print(id(c))
print(id(d))
