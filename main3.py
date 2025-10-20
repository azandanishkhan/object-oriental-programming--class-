class human :
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = human("Azan", 12)
person2 = human("Ahmed", 13)

print("Person 1 Name:", person1.name)
print("Person 2 Age:", person2.age)
print("{} is {} years old.".format(person1.name, person1.age))
print("{} is {} years old.".format(person2.name, person2.age))

