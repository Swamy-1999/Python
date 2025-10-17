# # Decorators let you add extra behavior to a function, without changing the function's code.

# # A decorator is a function that takes another function as input and returns a new function.

# def changecase(func):
#     def myinfunc():
#         return func().upper()
#     return myinfunc

# def addgreet(func):
#     def myinfunc():
#         return  'Hello ' +func()+ 'Have a nice day!'
#     return myinfunc


# @addgreet
# @changecase
# def func1():
#     return 'Aravind'

# @changecase         # Multiple decorators
# def func2():
#     return 'good morning'

# print(func1())
# print(func2())

import functools

def changecase(func):
#   @functools.wraps(func)
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)