import random
list_1= ["Rock","Paper","Scissor"]

while True:
    user_choice_1=int(input('''
Game start........
Enter 1 to play
Enter 2 to exit                                    
             '''))

    user_count=0
    comp_count=0
    if user_choice_1==1:
        for a in range(1,6):
            user_choice_2=(input('''
Enter 'r' or 'R' for rock
Enter 'p' or 'P' for paper
Enter 's' or 'S' for scissor                                    
                     '''))
            
            if user_choice_2=='r' or user_choice_2=='R':
                user_choice="Rock"
            elif user_choice_2=='p' or user_choice_2=='P':
                user_choice="Paper"
            elif user_choice_2=='s' or user_choice_2=='S':
                user_choice="Scissor"   
            
            comp_choice=random.choice(list_1)
            
            if user_choice==comp_choice:
                print(f"computer choice is {comp_choice}")
                print(f"your choice is {user_choice}")
                print("Game draw")  
                user_count=user_count+1
                comp_count=comp_count+1
               
            elif user_choice=="Rock":
                if comp_choice=="Paper":
                     print(f"computer choice is {comp_choice}")
                     print(f"your choice is {user_choice}")
                     print("you lose")
                     comp_count=comp_count+1
                     
                else:
                     print(f"computer choice is {comp_choice}")
                     print(f"your choice is {user_choice}")
                     print("you win")
                     user_count=user_count+1
            
            elif user_choice=="paper":
                if comp_choice=="Scissor":
                     print(f"computer choice is {comp_choice}")
                     print(f"your choice is {user_choice}")   
                     print("you lose")    
                     comp_count=comp_count+1
                else :    
                    print(f"computer choice is {comp_choice}")
                    print(f"your choice is {user_choice}")
                    print("you win")
                    user_count=user_count+1
            else:
                if comp_choice=="Rock":
                    print(f"computer choice is {comp_choice}")
                    print(f"your choice is {user_choice}")
                    print("you lose")
                    comp_count=comp_count+1
                else:
                    print(f"computer choice is {comp_choice}")
                    print(f"your choice is {user_choice}")
                    print("you win")
                    user_count=user_count+1
        
        if user_count==comp_count:
            print("Final = series Draw.....")
            print(f"your score out of 5 is {user_count} and computer score out of 5 is {comp_count}")    
        elif user_count>comp_count:
            print("Final = congratulation ,you win the series")  
            print(f"your score out of 5 is {user_count} and computer score out of 5 is {comp_count}")    
        else:
            print("Final = you lose the series, better luck next time")
            print(f"your score out of 5 is {user_count} and computer score out of 5 is {comp_count}")        
            
    else:
        break        