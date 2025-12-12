'''
QUIZ MASTER PROJECT  (4pts)
-------------------
The criteria for the project are on the website. Make sure you test this quiz with 
two of your student colleagues before you run it by your instructor.
'''
from pyglet.util import debug_print

overall_grade = 0
print("Welcome to the Legonds of Zelda Quiz!")


print("a. Zelda")
print("b. Gannon")
print("c. Mario")
print("d. Link")

user_input = input("Who do you play as in the Legonds of Zelda games? ").lower()
if user_input == "link" or user_input == "d":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was d, Link.")


print("a. 5")
print("b. 21")
print("c. 17")
print("d. 10")

user_input = input("How many Legonds of Zelda games are there? ").lower()
if user_input == "b" or user_input == "21":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was b, 21.")


user_input = input("What is the name of the sword that seals the darkness? ").lower()
if user_input == "the master sword" or user_input == "master sword":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it is The Master Sword.")

print("a. The Legonds of Zelda")
print("b. The Legonds of Zelda 2")
print("c. Skyward Sword")
print("d. Ocarina of Time")

user_input = input("What is the first game timeline wise? ").lower()
if user_input == "c" or user_input == "skyward sword":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was c, Skyward Sword.")

user_input = input("What iconic color does Link wear? ").lower()
if user_input == "green":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect he wears Green.")

print("a. 1992")
print("b. 2000 ")
print("c. 1979")
print("d. 1986")

user_input = input("What year did the first zelda come out? ").lower()
if user_input == "d" or user_input == "1986":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it came out in 1986.")


print("a. Satoshi Tajiri")
print("b. Shigeru Miyamoto")
print("c. Takashi Tezuka")
print("d. Masahiro Sakurai")

user_input = input("Who created the Legonds of Zelda? ").lower()
if user_input == "c" or user_input == "takashi tezuka" or user_input == "b" or user_input == "shigeru miyamoto" or user_input == "tezuka" or user_input == "miyamoto":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was b or c, Miyamoto or Tezuka.")

print("a. blue")
print("b. silver ")
print("c. gold")
print("d. purple")

user_input = input("What color is the Master Sword? ").lower()
if user_input == "d" or user_input == "purple":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was d,purple.")

print("a. Power,Courage,Wisdom")
print("b. Power,Integrity,Distruction")
print("c. Wisdom,Courage,Perseverance")
print("d. Strength,Integrity,Courage")

user_input = input("What are the three peices of the triforce? ").lower()
if user_input == "a" or user_input == "power,courage,wisdom":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was a, Power,Courage, and Wisdom.")

print("a. 0")
print("b. 3")
print("c. 5")
print("d. 2")

user_input = input("How many branches of the timeline are there? ").lower()
if user_input == "b" or user_input == "3":
    print("Correct!")
    overall_grade += 10
else:
    print("Incorrect it was b,3.")
print("")
print("")
print("You got",overall_grade,"% correct!")
if overall_grade >= 90:
    print("You got an A!")
elif overall_grade >= 80:
    print("You got an B!")
elif overall_grade >= 70:
    print("You got an C.")
elif overall_grade >= 60:
    print("You got an D.")
else:
    print("You got a F")