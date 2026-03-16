from argparse import ArgumentParser
from random import randint
import sys
from time import sleep

SHIP = 6
CAPTAIN = 5
CREW = 4

def results(message, pause=1):
   """Display a message and give user time to take it in
   
   Args:
      message (str): message to display
      pause (float): number of seconds to wait before moving on
   
   Side effects:
      outputs a message (standard output)
   """
   print(message)
   sleep(pause)
   
   

class Player:
   """ Ship captain Crew players
   
   Attributes: 
      name (str): players name
      ship (bool): has ship
      captain (bool): has captain
      crew (bool): has crew
      points (int): players score
   """
   
   def __init__(self, name):
      """initialize a new ship captain crew player

      Args:
          name (str): players name
          
      Side effects:
         creates attributes "name, ship, captain, crew, and points"
      """
      self.name = name
      self.ship = False
      self.captain = False
      self.crew = False
      self.points = 0
      
   def roll_dice(self):
      """generate five numbers between 1 and 6
      
      Returns:
         list of int: list of 5 nums representing the outcome of the roll

      """   
      dice = []
      for _ in range(5):
         dice.append(randint(1, 6))
      return dice
   
   def take_turn(self):
      """take a turn
      
      Side effects:
         may update one or more of the follwing attriutes:
            ship, captain, crew, and points
      """
      results(f"{self.name} it is your turn", 1)
      dice = self.roll_dice()
      results(f"You rolled {dice}. ", 2)
      if self.ship == False and SHIP in dice:
         self.ship = True
         results(f"You got a ship!", 0.5)
         dice.remove(SHIP)
      if self.captain == False and CAPTAIN in dice and self.ship:
         self.captain = True
         results(f"You got a captain!", 0.5)
         dice.remove(CAPTAIN)
      if self.crew == False and CREW in dice and self.captain:
         self.crew = True
         results(f"You got a crew!", 0.5)
         dice.remove(CREW)
      if self.crew:
         score = sum(dice)
         results(f"your roll is worth {score} points")
         if score > self.points:
            self.points = score
            results(f"Your score has been updated")
         else:
            results(f"thats not higher than your current score"
                    f"({self.points})")
            
      else:
         if not self.ship:
            results(f"you still need a ship")
         elif not self.captain:
            results(f"you still need a captain")
         else:
            results(f"you still need a crew")
            
      print()

def find_winner(players):
   best_score = 0
   winners = []
   for player in players:
      if player.points > best_score:
         best_score = player.points
         winners = player
      elif player.points == best_score:
         winners.append(player)
   names = []
   for winner in winners:
      names.append(winner.name)
   return " and ".join(names), best_score
   
def game(names):
   """run a game of ship captain crew
   
   Args:
      names (list of str): the players name
      
   Side effects:
      Writes to stdout.
   """
   players = []
   for name in names:
      players.append(Player(name))
   for round in range(3):
      results(f"ROUND {round + 1}")
      for player in players:
         player.take_turn()
         
   winners, best_score = find_winner(players)
   print(f"the winning score is {best_score}")
   print(f"congrats to {winners}")
   

def parse_args(arglist):
   """parse command line arguments
   Args:
      arglist (list fo str): list fo command line arguments
   Returns:
         namspace: a namespace with attribute 'names', whose value is a list of 
         a string such that each str is name of a player
   """
   parser = ArgumentParser()
   parser.add_argument("names", nargs="+", help = "the names of players")
   return parser.parse_args(arglist)

if __name__ == "__main__":
   #checks if script is being run as the main program
   args = parse_args(sys.argv[1:])
   game(args.names)
