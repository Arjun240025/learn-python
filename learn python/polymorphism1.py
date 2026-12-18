class animal():
    def sound(self):
        print("animal makes sound")
class dog(animal):
    def sound(self):#sound method overitten
        print("dog barks")
class bird():#again sound methos overitten 
    def sound(self):
        print("birds sing")

b1=bird() 
b1.sound()