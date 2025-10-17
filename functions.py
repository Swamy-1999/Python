# *args if you don't know how many arguments will be passed
# **kwargs if you don't know how many keyword arguments will be passed
# def my_func(title, *args, **kwargs):
#     print('Title:', title)
#     print('positional arguments:', args)
#     print('keyword arguments:', kwargs)
# my_func('User Name', 1, 2, 3, name='Alice', age=30)


'''def my_fun(name, **details):
    print('Name:', name)
    for key, value in details.items():
        print(f'{key}: {value}')
my_fun('Bob', age=25, city='New York', profession='Engineer')
'''



# SCOPE - A variable is only available from inside the region it is created. This is called scope.
# def my_fun():
#     x = 300  # local scrop
#     def inner_fun():   
#         print(x)
#     inner_fun()
# my_fun()

# x = 200  # global scope
# def my_fun():
#     print(x)
# my_fun()
# print(x)

x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)







# def my_func(*numbers):
#     if len(numbers) == 0:
#         return None
#     max_num = numbers[0]
#     for num in numbers:
#         if num > max_num:
#             max_num = num
#     return max_num
# print(my_func(3,5,7,2,8,1))

# def hello_fun():
#     return "Hello, World!"

# print(hello_fun())
# print(hello_fun().upper())

# def hello_fun(greeting, name):
#     return '{}, {}'.format(greeting, name)
# print(hello_fun('Hi', 'Aravind!'))

# def student_info(*args, **kwargs):   
#     print(args)  #tuple of positional arguments
#     print(kwargs)  #dictionary of keyword arguments

# # student_info('Maths', 'CompSci', name='John', age=22)

# cources = ['Math,English,CompSci']
# info = {'name' : 'Aravind', 'age' : 26, 'contact': 1234567890}
# message=student_info(*cources, **info)
# print(message)

# def get_func():
#     return 'Hello, Function!'
# message = get_func()
# print(message)

# def my_func(name, age):
#     # print('hello', name + ' you are', age +' years old')
#     print('hello', name, 'you are', age, 'years old right!')
# my_func('Aravind', '26')

# def fruity(fruits):
#     for fruit in fruits:
#         print(fruit)
# fruits = ['apple', 'banana', 'mango', 'grapes']
# fruity(fruits)

# def sum(x,y):
#     return x + y
# print(sum(5,10))
# res = sum(15,10)
# print(res)

# def my_function(name):
#   print("Hello", name)

# my_function(name = "Emil")

# def my_function(a, b, /, *, c, d):
#   return a + b + c + d

# result = my_function(5, 10, c = 15, d = 20)
# print(result)


