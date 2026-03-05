#functions 

def yes_no(question):

    """checks if it outputs yes or no"""

    while True:


        response = input("do you need help: ").lower()

        #yes or nah
        if response == "yes" or response == "y":
            return ("yes")
        elif response == "no" or response == "n":
            return("no")
        else:
            print(" Please choose one between yes or no?") 



def instructions():
    """ Prints instructions """

    print("""
        ***Instructions***
          Roll the dice to win !  

   """ )
#main routine

#ask the user if they want to see the instructions 
want_instructions = yes_no("Do you want to see the instructions?")

#display the instructions if user wants to see them
if want_instructions== "yes":
 instructions ()
   
print()
print("we are done")

