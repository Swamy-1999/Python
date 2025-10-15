message = 'Hello World'
print(message)
print(message[0])  # H
print(len(message))  # 11
print(message[-1])  # d
print(message.count('l'))  # 3 letter count
print(message.find('World'))  # 6 word starting index number
print(message[0:5])  # Hello
print(message.lower())  # hello world  
print(message.upper())  # HELLO WORLD
print(message.replace('World', 'There'))  # Hello There
print('Hello' in message)  # True
print('Hi' in message)  # False 
greeting = 'Hello'
name = 'Alice'
message = greeting + ', ' + name + '!'
print(message)  # Hello, Alice!
print(f'{greeting}, {name.upper}!')  # Hello, Alice!
print('{}, {}!'.format(greeting,name))  # Hello, Alice!
print(message.split())  # ['Hello,', 'Alice!']
print(message.strip('!'))  # Hello, Alice
print(dir(name))  # List of all string methods
print(help(str))  # Documentation for string methods