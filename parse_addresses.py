from argparse import ArgumentParser
import re
import sys


class Address:
    """Parses and stores information about a postal address including
        house number, street, city, state, and ZIP code.

        Attributes:
        address (str): the entire address as a string
        house_number (str): the house number of the address
        street (str): the street name
        city (str): the city
        state (str): the state
        zip (str): the zip code
    """
    def __init__(self, address):
        """Initializes instance of address class

        Args:
            address (str): a string representing the address

        Raises:
            ValueError: if format is invalid
            
        Side effects:
            strips self.addresses in order to match the patterns
            """
        self.address = address
        
        pattern = r"""(?x)
        ^(\S+)
        \s
        (.+)
        ,\s
        ([? a-zA-Z]+)
        \s
        (\w{2})
        \s
        (\d{5})"""
        
        match = re.search(pattern, address.strip())
        
        if match:
            self.house_number = match.group(1)
            self.street = match.group(2)
            self.city = match.group(3)
            self.state = match.group(4)
            self.zip = match.group(5) 
        else:
            raise ValueError
        
        
    def read_addresses(filepath):
        """ Reads and parses through the address file 

        Args:
            filepath (str): path to the addresses file

        Returns:
            list: returns the addresses from the file
            
        Side effects:
            addresses list gets filled with addresses after list comp
            """
        addresses = []
        with open(filepath, 'r', encoding="utf-8") as file:
            addresses = [Address(line) for line in file]
        return addresses 

   
    def __repr__(self):
        """Return a formal representation of the Address object.
         
         Returns:
            str: formatted string of the address and all of the components.
            """
        return (
             f"address:      {self.address}\n"
             f"house number: {self.house_number}\n"
             f"street:       {self.street}\n"
             f"city:         {self.city}\n"
             f"state:        {self.state}\n"
             f"zip:          {self.zip}"
         )


def parse_args(arglist):
    """ Parse command-line arguments.
    
    Expect one mandatory argument, the path to a file of addresses.
    
    Args:
        arglist (list of str): command-line arguments.
    
    Returns:
        namespace: an object with one attribute, file, containing a string.
        """
    parser = ArgumentParser()
    parser.add_argument("file", help="file containing one address per line")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    for address in Address.read_addresses(args.file):
        # the !r tells the f-string to use the __repr__() method to generate
        # a string version of the address object
        print(f"{address!r}\n")
