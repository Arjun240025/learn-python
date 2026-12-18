class shape():
    def area(self):
        return 0
class reactangle(shape):
    def area(self):#overritten
        l=10
        b=20
        print(l*b)
r1=reactangle()
r1.area()