# water intake
## Simple Water Intake Reminder 

A beginner-friendly, modular Python project that helps users track their daily water intake.
The program asks for the user’s name and daily water goal, then tracks glasses consumed while providing motivational messages until the goal is reached.

This project is great for learning:

User input handling

Loops

Validation

Basic program structure and functions
## Features

Asks the user for their name

Takes a daily water-intake goal (in glasses)

Tracks glasses consumed one by one

Provides motivation and progress updates

Congratulates the user upon reaching the goal

## How the Program Works
1. _get_user_name()

Prompts the user for their name and returns it.

2. get_water_goal()

Asks how many glasses of water the user wants to drink today

Ensures the input is a valid number

Returns the goal as an integer

3. tract_water_intake(name, goal)

(Note: The function name contains a typo but works as written.)

Shows a welcome message with the user’s name and goal

Asks the user to type "yes" each time they drink a glass of water

Tracks progress until the target glasses are reached

Prints motivational messages after each glass

Congratulates the user at completion

4. main()

Displays title banner

Gets name

Gets water goal

Runs the tracking function

##  Running the Program
Requirements

Python 3.x

Steps

Save your file as water_tracker.py.

Open your terminal or command prompt.

Run the script:

python water_tracker.py


Follow on-screen instructions.

##  Example Run
WATER INTAKE REMINDER
```bash
Please enter your name.
Your name: John
```
```bash
How many glasses of water do you want to drink today?
Enter number of glasses (example: 8): 5
```
```bash
Hello John! Your goal is to drink 5 glasses of water today
enter 'yes' each time you drink a glass of water.
```
```bash
Did you drink a glass now? (yes/no): yes

Great job John! You have completed 1 of 5 glasses.
Glasses remaining: 4
keep going!Stay hydrated
```
(…continues until all glasses are completed.)
## Project Structure
water_tracker.py   # Main program
README.md          # Documentation

## Author YUVIKA MUKHERJEE



