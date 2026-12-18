a={"name":"arjun","age":21}
print(a["name"])
print(a.keys())
print(a.values())
a["age"]=2#can be updated this way or use update keyword a.update({"age":2})
a["color"]="red"
print(a)
a.pop("age")#can also use del a["age"]
print(a)
#del a -deletes entire dict 
#a.clear() - clears contents of a dict