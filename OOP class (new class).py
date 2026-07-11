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
#omework 
class cat:
    def __init__(self):
        print('cat is created.')
    def whoAmI(self):
        print('I am a cat.')
    def hunt(self):
        print('cats can hunt.')
    def swim(self):
        print('cats cant swim.')

# create a cat instance
big_cat = cat()
# birdy.whoAmI()
# birdy.fly()
# birdy.swim()

# child class
class panther(cat):
    # We write parent class/classes inside parenthesis
    def __init__(self):
        # first -> we call __init__() of Super class (super() == cat)
        super().__init__()
        print('Panther is created.')
    # override the parent methods
    def whoAmI(self):
        print('I am an Panther.')
    # Since all the cats can hunt -> panther also can hunt
    # leave fly method as it is -> do not override
    def hunt(self):
        print('panther can hunt.')
    # Owls have night vision
    def sharp_claws(self):
        print('Panther has sharp claws.')

# create an Owl
black_cat = panther()
black_cat.whoAmI()
black_cat.hunt()
black_cat.swim()
black_cat.sharp_claws()