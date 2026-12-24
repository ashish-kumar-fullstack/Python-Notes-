class dog:
    def sound(self):
        print("Dog barks")
        
class cat:
    def sound(self):
        print("Cat meows")
        


def animal_sound(animal):
    animal.sound()
    
    
animal_sound(dog())
animal_sound(cat())