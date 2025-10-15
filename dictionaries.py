# dictonaries are key value pairs in python
student = {'name': 'sam', 'age': 20, 'courses':['Math','compsci']}
# print(student)
# print(student['name'])
# print(student.get('name'))
# print(student.get('phone'))
student.update({'name':'jane', 'phone': 12546})
# print(len(student))
# print(student.keys())
# print(student.values())
# print(student.items())


for key,value in student.items():
    print(key,value)
