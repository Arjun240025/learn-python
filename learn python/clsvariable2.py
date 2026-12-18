class Phone:
    chargertype = "C-TYPE"      # Class Variable

    def __init__(self, brand, price):
        self.brand = brand       # Instance Variable
        self.price = price       # Instance Variable

    def display(self):
        print("Brand:", self.brand)
        print("Price:", self.price)
        print("Charger Type:", self.chargertype)

Phone.chargertype="B-type"#this line is added at the last can modify the class variable using class name anytime seamlessly

samsung = Phone("Samsung", "10000")
samsung.display()

redmi = Phone("Redmi", "5000")
redmi.display()

google = Phone("Pixel", "5000")
google.display()
#variable that is declared under the class declration is called "class variable" and is common to all objects declared
# reduces time ! 
#the changes only in class variable and in the constructor not in the display or in the functions created