class phone():
    def __init__(self,brand,price,chargertype):
        self.brand=brand
        self.price=price
        self.chargertype=chargertype
    def display(self):
        print("brand:",self.brand)
        print("price:",self.price)
        print("chargertype:",self.chargertype)

        
samsung=phone("samsung","10000","btype")
samsung.display()
redmi=phone("redmi","50000","ctype")
redmi.display()
#variables used inside the constructor are called the "instance variables"