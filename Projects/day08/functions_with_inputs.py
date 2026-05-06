#--------
# Functions with inputs
#--------
"""
Previously, we've seen that functions allow us to package code into a named block which can be used repeatedly at a later point.

PAUSE 1 - Review
Create a function called greet().
Write 3 print statements inside the function.
Call the greet() function and run your code.
Inputs
By adding a variable name inside the parentheses when we create (define) a new function, it allows that function to take inputs when called.

That means we can modify how the function behaves each time by passing in different inputs.

# Creating the function
def myFunction(input):
    print(f"Hey! {input}")
# Using the function
myFunction("Tommy") 
# Will output "Hey! Tommy"
Inputs are Variables
When you create a function with inputs, you are defining a variable name that will be given to the data that is passed in.

The name of the input variable, e.g. name in this code here: def greet(name): is called the parameter.

The value of the value of the input variable, e.g. Angela when you call the previous greet function: greet("Angela") is called the argument.
"""

#--------
# Pause 1 - Review
#--------

# 3 print statements    
def greet():
    print("Function without input:\nHello ")
    print("World")
    print("!\n")

greet()


# 3 print statements with input    
def greet_with_input(location):
    print("Function with input:\nHello ")
    print(f"{location}")
    print(f"So, {location}... are you ready to rock?!\n")

greet_with_input("Mars")

greet_with_input("Cardiff")




#--------
# Pause 1 - Positional vs keyword arguments
#--------

"""
Multiple Inputs
You can have multiple inputs in functions. All you need to do is separate them with a comma ,.

PAUSE 1
Create a function with multiple inputs
"""

# Example 1, forename / surname
def greet_with_name(forename, surname):
    print(f"Hello {forename} {surname}")
    print(f"How do you do {forename} {surname}?")
    print(f"It could be said ... 'The name's {surname}, {forename} {surname}'")


greet_with_name("Jack", "Bauer")
greet_with_name("James", "Bond")
print("***\n***")
#--------
# Pause 2 - Positional vs keyword arguments
#--------
"""
PAUSE 2
Modify the function so that it prints the expected values.

def greet_with(name, location)
    Hello name
    What is it like in location
"""

def greet_with(name, location):
    print(f"Hello {name}")
    print(f"What is it like in {location}?!")


greet_with("Donna", "Barbados")
greet_with("James", "Hawaii")



"""
Positional Arguments
By default, when you create a function in Python, it will keep the order of arguments in the function definition.

e.g. In the function below, the first argument that goes in will always be printed before the second one. a = 2, b = 1

def my_function(a, b)
  print(a)
  print(b)
  
 my_function(2, 1)
 #It will print:
 # 2
 # 1
Keyword Arguments
You can use keywords when you provide the arguments when you call a function so that there is less confusion which value is assigned to which input parameter.
"""
print("\n")
greet_with(name="Spiderman", location="Forest Hill in Queens")
greet_with(location="Forest Hill in Queens", name="Spiderman") # same result as specifying keywords

