class person():
    def __init__(self,name):
        self.name=name
        print("the name is ",self.name)
class student(person):
    def __init__(self,grade,name):
        super().__init__(name)
        self.grade=grade
        print("the grade is ",self.grade)
    def display(self):
        print(self.name,self.grade)
s1=student("john","A")
s1.display()