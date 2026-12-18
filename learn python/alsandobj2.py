class goa():
    name="hello"
    drink=""
    def party(self):
        print("lets partyyy")
    def beach(self):
        print("lets enjoy beach")

ramesh=goa()#obj ramesh is assigned to class goa
suresh=goa()#obj suresh is assigned to class goa

print(ramesh.name)
ramesh.name="Ramesh"
suresh.name="Suresh"      #can assign a empty variable in a class
ramesh.drink="yes"        #can overitev the existing variables of a class too
suresh.drink="no"

print(ramesh.name)
print("drink:",ramesh.drink)
print(suresh.name)
print("drink:",suresh.drink)

ramesh.party()
suresh.beach()