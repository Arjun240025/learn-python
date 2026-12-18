class student():
    def __int__(self):
        self.name=""
        self.regno=123
    def display(self):
        print("name is:",self.name)
        print("regno is :",self.regno)
s1=student()
s2=student()

s1.name="arjun"
s1.regno=2117240070025
s2.name="devesh"
s2.regno=2117240070053

s1.display()
s2.display()