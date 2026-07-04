class Leopards:
    #class attribute
    family ='felidae'
    #instance attribute 
    #dunner
    #method are functions defined in class 
    #they arebehaviours of the object
    def __init__(self,name,colour,eye):
        self.name = name
        self.colour = colour
        self.eye = eye

#amur_leopards= Leopards('amur','cream','blue')
#snow_leopards = Leopards('snow','white','green-blue')
#print(f"the family of leopards of {snow_leopards.name} is {snow_leopards.__class__.family}")
    def can_climb(self, can_climb=True):
        if can_climb:
            return f"{self.name} can climb"
        else:
            return F"{self.name} can NOT climb"
    
    def can_hunt(self):
        return f"{self.name} can hunt"
    def can_camouflage(self,can_camouflage=True):
        if can_camouflage:
            return f"{self.name} can camouflage"
        else:
            return f"{self.name} can't camouflage"

snow_leopards = Leopards('snow','white','green-blue')
print(snow_leopards.can_climb())
print(snow_leopards.can_camouflage(False))
print(snow_leopards.can_hunt())