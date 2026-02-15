class animal:
    def __init__(self,animalname,animalcolor,animalsound):
        self.animal=animalname
        self.color=animalcolor
        self.sound=animalsound

    def animaldetails(self):
        print(f"name of the animal is {self.animal},color is {self.color},and sound is {self.sound}")


# 
# a=input("enter animal name:")
# b=input("enter animal color:")
# c=input("enter animal sound:")     *can be used for input but needs to repeat not much efficient:(
# 
# cat=animal(a,b,c)
# cat.animaldetails()


cat=animal("Cat","White","Meow")
cat.animaldetails()


dog=animal("Dog","Brown","Bark")
dog.animaldetails()

elephant=animal("Elephant","Grey","Truuu")
elephant.animaldetails()


#OUTPUT
#name of the animal is Cat,color is White,and sound is Meow
#name of the animal is Dog,color is Brown,and sound is Bark
#name of the animal is Elephant,color is Grey,and sound is Truuu
