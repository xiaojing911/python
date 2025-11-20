class Student:
    def __init__(self, name, age, address):
        self.name = None
        self.age = None
        self.address = None
        print(name, age, address)

for num in range(10):
    name = input("姓名:")
    age = int(input("年龄:"))
    address = input("地址:")
    stu = Student(name, age, address)
