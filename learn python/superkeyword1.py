class a():
    def __init__(self):
        print("A")
    def display(self):
        print("you are in class a")
class b(a):#class "a" inherited   since a is inherited class"b" uses class a's constructor(it can be used when constructor can only be declared in class "a")
    def __init__(self):
        super().__init__()#returns to parent class and the proceeds to the next statement followed
        print("B")
    def display(self):
        print("you are in class b")


obj1=b()

    