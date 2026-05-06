alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


import art
print(art.logo)

#  Hint 2 
# There are many approaches to do this. 
# 1. You can add more than 1 set of the alphabet into the List of alphabet letters. 
alphabet_v2 = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))



#--------
# Caeser Cipher Part 1 - encrypt
#--------
"""
You are going to build an encryption and decryption program using the Caesar cipher.

Demo
https://appbrewery.github.io/python-day8-demo/

TODO-1:
Create a function called encrypt() that takes original_text and shift_amount as 2 inputs.
"""

"""
TODO-2:
Inside the 'encrypt' function, shift each letter of the original_text forwards in the alphabet by the shift_amount and print the encrypted text.

You can use the built-in Python index() function to find out the position of an item in a list. e.g.

fruits = ["Apple", "Pear", "Orange"]
fruits.index("Pear") #1
e.g. If we have following values:

plain_text = "hello"
shift_amount = 1
The final encrypted output should be:

Here is the encoded result: ifmmp

Where each of the letters of 'hello' is shifted up by 1.

 Hint 1 
Let's breakdown the problem:
You need a for loop to loop through each of the letters in the plain_text.
Find the position of each letter in the alphabet List
Add the user desired shift_amount to the position to get the position of the encoded letter.
Find the corresponding letter for that position.
Add each encoded letter to a new string and print it out after the loop ends.
"""

"""
TODO-3:
Call the encrypt() function and pass in the user inputs. You should be able to test the code and encrypt a message.

TODO-4:
What happens if you try to shift the letter 'z' forwards by 9? Can you fix the code?

 Hint 2 
There are many approaches to do this. 
1. You can add more than 1 set of the alphabet into the List of alphabet letters. 
2. You can shift the shift_amount so that it is always within 0 - 25 and fits in the List.
3. You can use the modulo to get the remainder.    
"""

print("\n")
def encrypt(original_text, shift_amount):
    
    shifted_text = ""
        
    for letter in original_text:
                
        # shift by the amount (index of the letter looped e.g. if 'hello' then for 'h' the original index is 7, and plus whatever the shift amount is)
        new_position = alphabet.index(letter) + shift_amount # e.g. going from 7 -> 9
        print(f"original position prior modulo = {alphabet.index(letter)}, new position prior modulo = {new_position}")
        
        #  Hint 2 
        #  There are many approaches to do this. 
        #  3. You can use the modulo to get the remainder.            
        # Get not remainder from 25 (length of alphabet as 25)
        new_position = alphabet.index(letter) + shift_amount # e.g. going from 7 -> 9
        new_position %= len(alphabet)
        print(f"original position post modulo = {alphabet.index(letter)}, new position post modulo = {new_position}")
        
        #  Hint 2 
        #2. You can shift the shift_amount so that it is always within 0 - 25 and fits in the List.
        new_position = alphabet.index(letter) + shift_amount # e.g. going from 7 -> 9
        while new_position > 25:
            new_position -= 26  # Subtract one full alphabet length
        print(f"original position post while shift = {alphabet.index(letter)}, new position post while shift = {new_position}")
        
        # find new lettter once changed
        shifted_text += alphabet[new_position] #from the alphabet list stored above, identify the new position
        print(f"original letter = {letter}, shifted letter = {shifted_text}")
        
        
        
        

    print(f"Here is the encoded result: {shifted_text}")
    
    
encrypt(original_text=text,shift_amount=shift)
    
    

   
#--------
# Caeser Cipher Part 1 - decrypt
#-------- 
    
"""  
TODO-1:
Create a function called decrypt() that takes original_text and shift_amount as 2 inputs.

TODO-2:
Inside the decrypt() function, shift each letter of the original_text forwards in the alphabet backwards by the shift_amount and print the decrypted text.

 Hint 1 
You can multiply any number by -1 to make it a negative number.

TODO-3:
Combine the encrypt() and decrypt() functions into a single function called caesar().
Use the value of the user chosen direction variable to determine which functionality to use.
call the caesar function instead of encrypt/decrypt and pass in all three variables direction/text/shift.
 Hint 2 
Remember that when you multiply a number by -1 it will reverse its sign. e.g. 3 + ( 5 * -1) is the same as 3 - 5.
 Hint 3 
It should say:
Here is the encoded result: XXX

or

Here is the decoded result: XXX
"""

def decrypt(original_text, shift_amount):
    
    decoded_text = ""
        
    for letter in original_text:
        
        # shift by the amount (index of the letter looped e.g. if 'hello' then for 'h' the original index is 7, and plus whatever the shift amount is)
        new_position = alphabet.index(letter) - shift_amount # e.g. going from 7 -> 9
        print(f"original position prior modulo = {alphabet.index(letter)}, new position prior modulo = {new_position}")
        
        #  Hint 2 
        #  There are many approaches to do this. 
        #  3. You can use the modulo to get the remainder.            
        # Get not remainder from 25 (length of alphabet as 25)
        new_position = alphabet.index(letter) - shift_amount # e.g. going from 7 -> 9
        new_position %= len(alphabet)
        print(f"original position post modulo = {alphabet.index(letter)}, new position post modulo = {new_position}")
        
        #  Hint 2 
        #2. You can shift the shift_amount so that it is always within 0 - 25 and fits in the List.
        new_position = alphabet.index(letter) - shift_amount # e.g. going from 7 -> 9
        while new_position > 25:
            new_position -= 26  # Subtract one full alphabet length
        print(f"original position post while shift = {alphabet.index(letter)}, new position post while shift = {new_position}")
        
        # find new lettter once changed
        decoded_text += alphabet[new_position] #from the alphabet list stored above, identify the new position
        print(f"original letter = {letter}, shifted letter = {decoded_text}")
        
        
        
    print(f"Here is the decoded result: {decoded_text}")
    
    
decrypt(original_text=text,shift_amount=shift)




#--------
# Caeser Cipher Part 2 - combined
#-------- 

"""
TODO-1:
Create a function called decrypt() that takes original_text and shift_amount as 2 inputs.

TODO-2:
Inside the decrypt() function, shift each letter of the original_text forwards in the alphabet backwards by the shift_amount and print the decrypted text.

 Hint 1 
You can multiply any number by -1 to make it a negative number.
TODO-3:
Combine the encrypt() and decrypt() functions into a single function called caesar().
Use the value of the user chosen direction variable to determine which functionality to use.
call the caesar function instead of encrypt/decrypt and pass in all three variables direction/text/shift.
 Hint 2 
Remember that when you multiply a number by -1 it will reverse its sign. e.g. 3 + ( 5 * -1) is the same as 3 - 5.
 Hint 3 
It should say:
Here is the encoded result: XXX

or

Here is the decoded result: XXX
"""


def caesar(original_text, shift_amount, user_option):
    output_text = ""
    
    for letter in original_text:
        
        if user_option == "decode":
        
            shift_amount *= -1 # multiply by -1 to reverse
            
        shifted_position = alphabet.index(letter) + shift_amount
        shifted_position %= len(alphabet)
        output_text += alphabet[shifted_position]     
    
    
    print(f"Here is the {user_option}d result: {output_text}")
    

caesar(original_text=text, shift_amount=shift,user_option=direction)




