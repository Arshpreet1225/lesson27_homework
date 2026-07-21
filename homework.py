class dog():
    species="dog"
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed
obj1=dog("max","german shepierd")
obj2=dog("bella","shitzu")
print("name:",obj1.name,"breed:",obj1.breed,"species:",obj1.species)
print("name:",obj2.name,"breed:",obj2.breed,"species:",obj2.species)