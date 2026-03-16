from math import cos, dist, radians, sin

class Car:
   '''
   class Car calculates the starting position of the car, and takes into account
   any turns and driving distance of the car. 
   
   Attributes: 
      x (float): x is the starting x coordinate of the car, with default of 0
      y (float): y is the starting y coordinate of the car, with a default of 0
      heading (float): the starting heading, with a default of 0
      
   '''
   def __init__(self, x = 0, y = 0, heading = 0):
      """ This is the intializing function that decalres our
      arguments/attributes for the class

      Args:
          x (float): x is the starting x coordinate of the car, with default of 0
          y (float): y is the starting y coordinate of the car, with a default of 0
          heading (float): the starting heading, with a default of 0
      """
      self.x = x
      self.y = y
      self.heading = heading
      
   def turn(self, degrees):
      '''
      the turn() function takes degrees to help the car turn in the class
      
      Args: 
         degrees (float): degrees taken in a float on how many degrees the car 
         will turn
      
      Side effects:
         heading (float): heading will update based on degrees given in argument
      '''
      if degrees >= 0:
         #clockwise
         self.heading += degrees
         self.heading %= 360
      elif degrees < 0:
         #counterclockwise
         self.heading += degrees
         self.heading %= 360
      
   def drive(self, distance): 
      '''
      The drive() function takes in a distance for how far the car will travel
      
      Args:
         distance (float): takes a float on how far the car will travel
      
      Side effects:
         x (float): x will update based on distance given in argument
         y (float): y will update based on distance given in argument
      
      '''
      self.x += distance*(sin(radians(self.heading)))
      self.y -= distance*(cos(radians(self.heading)))
      
def sanity_check():
   """ sanity_check() invokes the class by making instances of the class
   
   Side effects:
      print statement at the end that gives location coordinates and heading.
   """
   example1 = Car()
   example1.turn(90)
   example1.drive(10)
   example1.turn(30)
   example1.drive(20)
   print(f"Location: {example1.x}, {example1.y} \nHeading: {example1.heading}")
   return example1
      
if __name__ == "__main__":
   sanity_check()