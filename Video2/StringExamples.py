message='Hello World'
print(len(message))
# String Slicing
print(message[0:5])
print(message[:5])
print(message[6:])
print(message.lower())
print(message.upper())
print(message.count('l')) #prints the no of times it occurs
print(message.find('l')) #Prints the index of first occurence
new_message=message.replace("World","Universe")
print(new_message)
greeting='Hello'
name='Ranjani'
welcome_message=greeting+name
print(welcome_message)
welcome_message2=greeting+' '+name+' Welcome!.'
print(welcome_message2)
welcome_message3='{}, {} welcome!'.format(greeting,name) #using Format for concatenation
print(welcome_message3)
#fstrings used instead of format in python 3.6 or above
welcome_message4=f'{greeting}, {name.upper()} Welcome!'
print(welcome_message4)
print(dir(message))