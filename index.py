def greet():
    print("Hello!")

greet()


def greet(name):
    print("Hello", name)

greet("Rahul")



def add(a, b):
    return a + b

result = add(10, 20)
print(result)


def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Rahul", 20)


def greet(name="User"):
    print("Hello", name)

greet()
greet("Aman")