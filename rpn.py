from argparse import ArgumentParser
import sys


def evaluate(postfix):
    """evaluate() is how the arithmetic equation is solved. It iterates through
    the postfix variable (string) to complete reverse polish notation. 

    Args:
        postfix (string): postfix is the string containing the operators 
        and operands.
        
    Returns:
        stack (list): With the arithmetic we perform, our output ends up in 
        the list, stack.
    
    Side effects: 
        if it is 
    """
    stack = []
    postfix = " "
    x = postfix.split(" ")
    
    for item in x:
        if item == "+":
            num1 = stack.pop()
            num2 = stack.pop()
        elif item == "-":
            num1 = stack.pop()
            num2 = stack.pop()
        elif item == "*":
            num1 = stack.pop()
            num2 = stack.pop()
        elif item == "/": 
            num1 = stack.pop()
            num2 = stack.pop()
        else:
            stack.append(float(item))

def main(filepath):
    """Main() is a function that reads our file and prints out the expression
        and final result.

    Args:
        filepath (string): Filepath is the file that is being opened and read.
    
    Returns:
        expression (string): this is the arithmetic expression
        result (string): this is the result of the arithmetic expression
        
    """
    with open(filepath, "r", encoding = 'UTF=8') as filep:
        for line in filep:
            expression = line.strip()
            result = evaluate(expression)
            print(f"{expression} = {result}")

def parse_args(arglist):
    """ Process command line arguments.
    
    Expect one mandatory argument (a file containing postfix expressions).
    
    Args:
        arglist (list of str): arguments from the command line.
    
    Returns:
        namespace: the parsed arguments, as a namespace.
    """
    parser = ArgumentParser()
    parser.add_argument("file", help="file containing reverse polish notation")
    args = parser.parse_args(arglist)
    return args


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.file)
