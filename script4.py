class Animal:
    def __init__(self, name,age=18):
       self.name=name
       self.age=age
p1=Animal("Emily")
p2=Animal("mary",23)
print(p1.age)
print(p2.name,p2.age)
p1.age=30
print(p1.age)
