# new turing
age = 15
if age <= 12:
    print("Child ticket")
is_student = True
if is_student == True :
    print("Student discount")
day = "Sat"
if day == "Sat" :
    print("Weekend price")
else:
    print("Weekday price")  

# elif
score = 75
if score >= 90:
    print("Excellent")
elif score >= 70:
    print("Good")
else:
    print("Needs improvement")

# greeting machine
language = "gobblygook"
if language == "English":
    print("Hello!")
elif language == "Spanish":
    print("¡Hola!")
elif language == "French":
    print("Bonjour!")
elif language == "German":
    print("Hallo!")
elif language == "Italian":
    print("Ciao!")
elif language == "gobblygook":
    print("Gobblygoo!")  
else:
    print("I don't know this language yet")

# plural machine
word = "party"
dict = {"fox": "foxen", "child": "children", "goose": "geese", "man": "men", "woman": "women"}

if word in dict:
    print(dict[word])

elif word[-1] == "x" or word[-1]== "z" :

    print(word + "es")

elif word[-1] == "y" and word[-2] not in "aeiou":
    print(word[:-1] + "ies")

else:
    print(word + "s")
