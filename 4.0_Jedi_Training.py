# 4.0 Jedi Training (40pts)  Name:William Beeman
#BELOW EACH PROGRAM LIST THE MISTAKES FOUND

#1. Make the following program work. (3 mistakes)  (3pts)
# midichlorians = float(input("Enter midichlorian count: "))
# if midichlorians > 10000:
#    print("You have serious Jedi potential")
# else:
#    print("Jedi, you will never be.")
#1 colin at the end of the if statement
#2 two parentheses on input
#3 else instead of elif

# 2. Make the following program work. (3 mistakes)  (3pts)
   
# x = float(input("Enter a number: "))
# if x == 3:
#     print("You entered 3")

#1 make the input a float
#2 add a = and : to the if statement
#3 Tab stuff

# 3. Make the following program work. (4 mistakes)  (4pts)
   
# answer = input("What is the name of Poe Dameron's Droid? ")
# if answer == "BB8":
#      print("Correct!")
# else:
#     print("Incorrect! It is BB8.")

#1   : after else
#2 double = on the if
#3 a to answer
#4 Tab back

# 4. Make the following program work. (4 mistakes) (4pts)
   
# jedi = input("Name one of the top 3 greatest Jedi.").lower()
# if jedi == "Yoda" or jedi == "Luke Skywalker" or  jedi == "Obi-Wan Kenobi":
#     print("That is correct!")


# 1 add the jedi == to all the or statements
# 2 change x to jedi
# 3 parenteses around print
# 4 Tab over


# 5. Make the following program work whether they enter a, A, Jedi Master or jedi master
#    Print "Not a choice!" if they don't choose any of the three and set sensitivity to blank text.  (6pts)
   
# print("Welcome to the Jedi Academy!")
#
# print("a. jedi master")
# print("b. sith lord")
# print("c. droid")
#
# user_input = input("Choose a character?").lower()
#
# if user_input == "a" or user_input == "jedi master":
#    sensitivity = int(1000)
# elif user_input == "b" or user_input == "sith lord":
#    sensitivity = int(900)
# else user_input == "c" or user_input == "droid":
#    sensitivity = int(0)
#
# print("Sensitivity: ",sensitivity)




'''
6. NUMBER ANALYSIS PROGRAM  (10pts)
-----------------------
Create a program that asks the user for a number and then analyzes it to determine if it is:
1.) odd or even
2.) positive, negative or zero
3.) inclusively between -100 and +100

A small report will then be printed. Use the following to test your program:

In: 32  
Out:  Test 1: Even
    Test 2: Positive
    Test 3: Inclusive

In: -123  
Out:  Test 1: Odd
    Test 2: Negative
    Test 3: Exclusive
'''
# number = int(input("Insert whole number here: "))
# if number % 2 == 1:
#      print("Your number is Odd.")
# else:
#     print("Your number is even.")
# if number > 0:
#     print("Your number is positive.")
# elif number < 0:
#     print("Your number is negative.")
# else:
#     print("Your number is equal to 0.")
# if number >= -100 and number <= 100:
#     print("Your number is Inclusive.")
# else:
#     print("Your number is Exclusive.")





'''
GRADING 2.0    (10pts)
-------------------
Copy your Grading 1.0 program below and then modify it to also print out the letter grade depending on the numerical grade.
If they fail, tell them to "Transfer to Johnston!"
'''
# sem_grade = float(input("Enter your semester grade: "))
# final_exam = float(input("Enter your final exam score: "))
# exam_worth = float(input("Enter final exam worth: "))
# sem_grade_worth = exam_worth / 100
# overall_grade = sem_grade * ( 1 - sem_grade_worth ) + final_exam * (exam_worth / 100)
# print(overall_grade)
# if overall_grade >= 90:
#     print("You got an A!")
# elif overall_grade >= 80:
#     print("You got an B!")
# elif overall_grade >= 70:
#     print("You got an C.")
# elif overall_grade >= 60:
#     print("You got an D.")
# else: overall_grade < 60:
#     print("Transfer to Johnston!")