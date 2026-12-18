class calculator():
    def __init__(self,a,b):#this a and b can be taken same as nu1 and num2  liike easier to understand or like previous program
        self.num1=a
        self.num2=b
    def add(self):
        print("add:",self.num1+self.num2)
    def sub(self):
        print("sub:",self.num1-self.num2)
    
obj1=calculator(10,2)
obj1.add()
obj2=calculator(5,3)
obj2.sub()
