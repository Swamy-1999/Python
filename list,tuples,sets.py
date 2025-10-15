# List - it allows to work with list of items
# List can hold different data types


courses = ['History', 'Math', 'Physics', 'CompSci']

# print(courses)  # ['History', 'Math', 'Physics', 'CompSci']
# print(len(courses))  # 4
# print(courses[0])  # History
# print(courses[-1])  # CompSci
# print(courses[0:2])  # ['History', 'Math']
# print(courses[2:])  # ['Physics', 'CompSci']
# print(courses[:2])  # ['History', 'Math']
# print(courses[:])  # ['History', 'Math', 'Physics', 'CompSci]

# # Modify List
# courses.append('Art')
# print(courses)  # ['History', 'Math', 'Physics', 'CompSci', 'Art']
# courses.insert(0, 'Biology')    
# print(courses)  # ['Biology', 'History', 'Math', 'Physics', 'CompSci', 'Art']
# courses.remove('Math')
# print(courses)  # ['Biology', 'History', 'Physics', 'CompSci', 'Art']

# courses = ['History', 'Math', 'Physics', 'CompSci']
# courses_2 = ['Art', 'Education']
# courses.extend(courses_2)
# print(courses)  # ['History', 'Math', 'Physics', 'CompSci', 'Art', 'Education']
# courses.append(courses_2)
# print(courses)  # ['History', 'Math', 'Physics', 'CompSci',['Art', 'Education']]
# courses.pop()  # removes last item
# print(courses)  # ['History', 'Math', 'Physics', 'CompSci']
# courses.reverse()
# print(courses)  # ['CompSci', 'Physics', 'Math', 'History']

#  sorting list
courses = ['History', 'Math', 'Physics', 'CompSci']
numbers = [3, 1, 4, 2, 5]
# courses.sort()
# numbers.sort()
# print(courses)  # ['CompSci', 'History', 'Math', 'Physics']
# print(numbers)  # [1, 2, 3, 4, 5]
# courses.sort(reverse=True)
# numbers.sort(reverse=True)
# print(courses)  # ['Physics', 'Math', 'History', 'CompSci']
# print(numbers)  # [5, 4, 3, 2, 1]
# print(sorted(courses))  # ['CompSci', 'History', 'Math', 'Physics']

# print(min(numbers))  # 1
# print(max(numbers))  # 5    
# print(sum(numbers))  # 15

# print(courses.index('Math'))  # 2
# print('Math' in courses)  # True
# print('Art' in courses)  # False

# Looping values in list

# for course in courses:
#     print(course)

# for index, course in enumerate(courses, start=1):
#     print(index, course)

# print(', '.join(courses))  # History, Math, Physics, CompSci
# new_courses = ' - '.join(courses) 
# print(new_courses)  # History - Math - Physics - CompSci

# Tuples - it is immutable (cannot be modified)
# Tuples are faster than list

# # Mutable
# list_1 = ['History', 'Math', 'Physics', 'CompSci']
# list_2 = list_1
# print(list_1)
# print(list_2)
# list_1[0] = 'Art'
# print(list_1)
# print(list_2)   

# Immutable
# tuple_1 = ('History', 'Math', 'Physics', 'CompSci')
# tuple_2 = tuple_1
# print(tuple_1)
# print(tuple_2)
# tuple_1[0] = 'Art'  # TypeError: 'tuple' object does not support item assignment
# print(tuple_1)
# print(tuple_2)

# Sets - it is unordered collection of unique items
# It is used to perform mathematical set operations like union, intersection, difference, symmetric difference
# cs_courses = {'History', 'Math', 'Physics', 'CompSci'}
# print(cs_courses)  # {'Math', 'CompSci', 'History', 'Physics'}
# print('math' in cs_courses)  # False case sensitive
# print('Math' in cs_courses) # True



# Empty list
empty_list = []
empty_list = list()
print(type(empty_list))  # <class 'list'>

# Empty tuple
empty_tuple = ()
empty_tuple = tuple()
print(type(empty_tuple))  # <class 'tuple'>


# Empty set
empty_set = {} # This creates an empty dictionary, not a set
empty_set = set()
print(type(empty_set))  # <class 'set'>