class vehicle():
    def __init__(self,maxspeed,mileage):

     self.maxspeed=maxspeed
     self.mileage=mileage 
     
     
    def display(self):
       print( f'hi your vehicle maximum speed is {self.maxspeed} and mileage of your vehice is {self.mileage} kilometres')
s1=vehicle(254,122)
s1.display()  

# Write a program to create a class Vehicle and perform the following tasks - 1. Create an __init__ method with arguments - max_speed and mileage 2. Create an object of class Vehicle and pass the maximum speed and mileage of the car 3. Print the values of max_speed and mileage by using the object
