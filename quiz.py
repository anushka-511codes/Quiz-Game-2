print("Welcome to the Quiz Game!")
name = input("What is your name? ")
print("Hello", name)

score = 0

print("Question 1: What is the full form of AI?")
print("1. Automatic Internet")
print("2. Artificial Intelligence")
print("3. Advanced Input")

answer = input("Your answer (1/2/3): ")

if answer == "2":
    print("Correct!")
    score = score + 1
else:
    print("Wrong. The correct answer was 2.")

print("Question 2: What is the full form of AWS?")
print("1. Amazon Web Services")
print("2. Apple Web System")
print("3. Auto Work Software")

answer = input("Your answer (1/2/3): ")

if answer == "1":
    print("Correct!")
    score = score + 1
else:
    print("Wrong. The correct answer was 1.")

print("Question3: what is full form of LLM?")
print("1:little Larning Machine")
print("2:Large Language Model")
print("3:Logical Learning Model")

answer = input("Your answer (1/2/3):")

if answer == "2":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 2.")


print("Question 4: what does CPU stand for?")
print("1: Central Processing Unit")
print("2: Computer Personal Unit")
print("3: Central Program Unit")

answer = input("Your answer (1/2/3):")

if answer == "1":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 1.")

print("Question 5: what is the brain of a computer?")
print("1:RAM")
print("2:Keyboard")
print("3:CPU")

answer = input("Your answer (1/2/3):")

if answer == "3":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 3.")

print("Question 6: what does RAM stand for?")
print("1: Random Access Memory")
print("2: Read Access Memory")
print("3: Rapid Access Memory")

answer = input("Your answer (1/2/3):")

if answer == "1":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 1.")

print("Question 7: what does ROM stand for?")
print("1: Read Only Memory")
print("2: Random Access Memory")
print("3: Rapid Access Memory")

answer = input("Your answer (1/2/3):")

if answer == "1":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 1.")

print("Question 8: which is used to create a website?")
print("1:HTML")
print("2:CSS")
print("3:c")

answer = input("Your answer (1/2/3):")

if answer == "1":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 1.")

print("Question 9: which is programming language?")
print("1:CSS")
print("2:windows")
print("3:python")

answer = input("Your answer (1/2/3):")

if answer == "3":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 3.")

print("Question 10: what does HTML stand for?")
print("1: Hyper Text Markup Language")
print("2: High Tech Modern Language")
print("3: Home Tool Markup Language")

answer = input("Your answer (1/2/3):")

if answer == "1":
    print("Correct!")
    score=score+1
else:
     print("Wrong. The correct answer was 1.")




print("Your score:", score)