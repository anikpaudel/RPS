# Check that users have entered a valid 
# option based on a list
def string_checker(question, valid_ans):

    eror = f"please enter a valid option from the following list : {valid_ans}"
    
    while True:
         
        #get user responce and make sure its lowercase
        user_response = input(question).lower()

        for item in valid_ans:
            # check if the user response is a word in the list  
            if   item == user_response  :
                return item
            #check if the user responce is the same as
            #the first letter of an item in list  
            elif user_response == item[0]:
                 return item 
        
         # print eror if the user does  not enter something that is valid
        print(eror)
        print()





#main routine




yes_no = ["yes","no"]   
rps_list = ["rock","paper","scissors","xxx"]

want_instruction = string_checker("Do you want to see the instruction? : ",yes_no)

print("You chose: ", want_instruction)

user_choice = string_checker (question="Choose Rock, Paper or Scissors: ", valid_ans=rps_list)
print("You chose: ", user_choice)






