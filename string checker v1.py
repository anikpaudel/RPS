def int_check(question):

    while True:
        error = "Please enter an integer that is 1 or more. "
        
        to_check = input (question)
            
        #check for infinite mode
        if to_check == "":   
         return "infinite"



        try:
            response = int(to_check)
            #checks that the number is more than /equal to 13
            if response  < 1:
                print (error)
            else:
                return response

        except ValueError:
            print(error)
            

#Main routine starts here

#intiliase game variables

#instructions

#ask user for number of rounds / infinite mode
num_rounds = int_check("how many rounds would you like ? Push <enter> for infinite mode : ")

#game loop starts here 

#Game loop starts here 

#game loop ends here 

#game history / statistics area 


