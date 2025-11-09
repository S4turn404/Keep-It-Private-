#Write a program to create a class with following variables and methods - 
# 1. Private variable named privateVar that contains an integer value
#  2. Create a private function privMeth that prints a message 
# 3. Create a function hello that prints the value of privateVar
#  4. Create an object for the class and call all the functions.


class Computers:
    def __init__ (self,privatevar):
        self.__privatevar = privatevar
    def display(self):
        print(self.__privatevar)

a= Computers(234)
a.display()

a. __price = 242324352435

a.display()