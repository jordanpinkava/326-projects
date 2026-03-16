"""Compute a team's score for a (fictitious) word game.

In this game, two players independently find words in a matrix of letters.
Each player's words are added to a text file with one word per line. Duplicates
are removed from each player's list. For each word that appears on both players'
lists, the team's score increases by the number of letters in the word minus 2
(words less than three characters long are not worth any points).
"""


from argparse import ArgumentParser
import sys



class PlayerWords:
    """PlayerWords looks at files of words written by each character and gives
    points based on the overlapping words in each file.
    
    Attributes:
        filepath (str): the filepath for the first players words
        
    Side effects:
        adds words to self.words and changes the set
    """
    def __init__(self, filepath):
        """__init__ initializes our class and opens + reads the files for the 
        game

        Args:
            filepath (str): the files to be read for the players words
        """
        self.words = set()
        with open (filepath, "r", encoding  = "utf-8") as fp:
            for line in fp:
                word = line.strip()
                self.words.add(word)
                
    def score(self, player2):
        """Calculates the score based on how many words overlap in the two files

        Args:
            player2 (str): players file of words

        Returns:
            score: the score that the players earned total
        """
        score = 0
        for word in self.words & player2.words:
            count = len(word) - 2
            if count > 0:
                score += count
        return score


def main(fp1, fp2):
    """Gives the final score of the two players overalpping words. Makes an
    instance of the PlayerWords class.

    Args:
        fp1 (str): filepath for player1
        fp2 (str): filepath for player 2
        
    Side effects:
        an instance is made of the class PlayerWords
    """
    player_1_score = PlayerWords(fp1)
    player_2_score = PlayerWords(fp2)
    team_score = player_1_score.score(player_2_score)
    print(f"Your team scored {team_score} points!")
                
    


def parse_args(arglist):
    """Parse command line arguments.
    
    Expect two mandatory arguments:
        - str: path to a text file containing words found by player 1.
        - str: path to a text file containing words found by player 2.
    
    Args:
        arglist (list of str): arguments from the command line.
    
    Returns:
        namespace: the parsed arguments, as a namespace.

    """
    parser = ArgumentParser()
    parser.add_argument("wordfile1", help="file containing player 1's words")
    parser.add_argument("wordfile2", help="file containing player 2's words")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.wordfile1, args.wordfile2)
