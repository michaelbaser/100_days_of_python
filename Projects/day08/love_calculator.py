#--------
# Love calculator
#--------
"""
💪 This is a difficult challenge! 💪 

You are going to write a function called calculate_love_score() that tests the compatibility between two names.  To work out the love score between two people: 

1. Take both people's names and check for the number of times the letters in the word TRUE occurs.   

2. Then check for the number of times the letters in the word LOVE occurs.   

3. Then combine these numbers to make a 2 digit number and print it out. 

e.g.

name1 = "Angela Yu" name2 = "Jack Bauer"

T occurs 0 times 

R occurs 1 time 

U occurs 2 times 

E occurs 2 times 

Total = 5 

L occurs 1 time 

O occurs 0 times 

V occurs 0 times 

E occurs 2 times 

Total = 3 


Love Score = 53

Example Input 

calculate_love_score("Kanye West", "Kim Kardashian")

Example Output

42


How to test your code and see your output?

Udemy coding exercises do not have a console, so you cannot use the input() function. You will need to call your function with hard-coded values like so:

def calculate_love_score(name1, name2):
  # your code here
 
# Call your function with hard coded values
calculate_love_score("Kanye West", "Kim Kardashian")
"""



def calculate_love_score(name1, name2):
    name1 = name1.lower()
    name2 = name2.lower()
    combined_name = name1 + name2
    # print(name1, name2)
    
    t_count = combined_name.count("t")
    r_count = combined_name.count("r")
    u_count = combined_name.count("u")
    e_count = combined_name.count("e")
    total_for_true = t_count + r_count + u_count + e_count 
    
    l_count = combined_name.count("l")
    o_count = combined_name.count("o")
    v_count = combined_name.count("v")
    e_count = combined_name.count("e")
    total_for_love = l_count + o_count + v_count + e_count  
    
    # Then combine these numbers to make a 2 digit number and print it out. 
    love_score = int(str(total_for_true) + str(total_for_love))
    
    
    print(love_score)


calculate_love_score("Kanye West", "Kim Kardashian")