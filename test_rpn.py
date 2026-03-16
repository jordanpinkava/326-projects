from rpn import evaluate
from math import isclose


#need to use isclose for stuff too
def test_happy_function():
   """happy_test_function tests the evaluate() function from our RPN file

   Args:
       none specified
   Returns:
      True (bool): True will return if the test is True
      or is it a float bc evaluate returns a float?
   Raises:
      Assertion Error: an assertion error will rise if the result is false
   """
   assert isclose(evaluate("3 5 +"), 8.0)
   assert isclose(evaluate("10 5 -"), 5.0)
   assert isclose(evaluate("2 4 *"), 8.0)
   assert isclose(evaluate("6 3 /"), 2.0)
   assert isclose(evaluate("6 3 3 / +"), 7.0)
   assert isclose(evaluate("4 2 * 5 +"), 13.0)
def test_edge_function():
   """edge_test_function tests the evaluate() function from our RPN file

   Args:
       none specified
   Returns:
      True (bool): True will return if the test is True
   Raises:
      Assertion Error: an assertion error will rise if the result is false
   
   """
   assert evaluate("5") == 5.0
   assert evaluate("5.0") == 5.0
   assert evaluate("-5") == -5.0
   assert evaluate("50") == 50.0
   
   
   
   
   
   
   