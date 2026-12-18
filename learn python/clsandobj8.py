class fruit():
    def __init__(self,col):#it is called like apple=fruit(apple),since we added the parameter in the object itself then apple=fruit(apple,color),since apple in the parameter is not shown and is taken actions in background
        self.color=col#default can be updated

apple=fruit("red") #pass the color variable as a parameter through the object
print(apple.color)
