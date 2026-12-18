class teacher():
    def __init__(self,name,regno):
        self.name=name 
        self.regno=regno 
    def display(self):
        print("name is:",self.name)
        print("regno is :",self.regno)

t1=teacher("arjun","123")
t2=teacher("devesh","321")

t1.display()
t2.display()
