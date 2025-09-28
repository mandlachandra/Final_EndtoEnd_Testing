class Car:

    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def start(self):
        print(f"The car with {self.brand} with {self.model} is starting....")

    def stop(self):
        print(f"{self.brand} with {self.model} is stopped")

#object creation
c = Car("BMD","X5")

#access attributes
print(c.model)
print(c.brand)

#call method
c.start()
c.stop()

class Student:

    school = "ABC School" #class variable

    def __init__(self,name):
        self.name = name #instance variable

    def show(self):
        print(f"My name is {self.name} and i study in {Student.school}")

    @classmethod
    def change_school(cls,new_school):   #class method
        cls.school = new_school

    @staticmethod
    def info():
        print("This is student class")

s1 = Student("chandra")
s1.show()

Student.change_school("XYZ School")
s1.show()

Student.info()