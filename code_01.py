#-------------------------------------------------------------------------------
#SIMPLE WATER INTAKE REMINDER (Modular beginner project)
#-------------------------------------------------------------------------------
#Features:
#1.Take user's name and daily water goal
#2. Track progress until goal is achieved
#3. Provide motivational messages
#-------------------------------------------------------------------------------

def _get_user_name():
    print ("\nPlease enter your name.")
    return input("Your name:")

def get_water_goal():
    while True:
        print("\nHow many glasses of water do you want to drink today?")
        goal_input=input("Enter number of glasses (example: 8)")

        if goal_input.isdigit():
            return int(goal_input)
        else:
            print("Invalid input! Please enter a valid number.")

def tract_water_intake(name,goal):
    glasses_drank=0
    print("\n-----------------------------------------------------------------------")
    print(f"Hello {name}! Your goal is to drink {goal} glasses of water today")
    print("enter 'yes' each time you drink a glass of water.")
    print("--------------------------------------------------------------------------")

    while glasses_drank<goal:
        answer=input("\nDid you drink a glass now?(yes/no):").lower()
        if answer=='yes':
            glasses_drank+=1
            remaining=goal-glasses_drank
            print(f"\nGreat job {name}! You have completed {glasses_drank} of {goal} glasses.")
            print(f"GLasses remaining: {remaining}")
            if remaining==0:
                print("\n-----------------------------------------------------------------------")
                print("CONGRATULATIONS! You reached your daily water goal!")
                print("=========================================================================")
            else:
                print("keep going!Stay hydrated")
        else:
            print("\nRemember to drink water regularly")

def main():
    print("=========================================================================")
    print("WATER INTAKE REMINDER")
    print("=========================================================================")
    name=_get_user_name()
    goal=get_water_goal()
    tract_water_intake(name,goal)
print("\n========================================================================")
#run the program
main()