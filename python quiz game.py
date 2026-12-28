# python quiz game

questions = (("How many elements are there in a periodic table?: "),
             ("which animal lays the largest eggs?: "),
             ("what is the most abundant gas in earts atmosphere?: "),
             ("How many bones are there in human body?: "),
             ("which planet in the solar sysytem is the hottest?: "))
options = (("A.116","B.117","C.118","D.119"),
           ("A. whale","B. Crocodile","C. ostrich","D. elephant"),
           ("A. Nitrogen","B. oxygen","C. cbd","D. Hydrogen"),
           ("A.206","B.207","C.208","D.209"),
           ("A. Mercury","B. Venus","C. Earth","D. Mars"))

answers = ("C","C","A","A","B")

guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A,B,C,D)"). upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score +=1
        print("correct")
    else:
        print("incorrect!")
        print(f"{answers[question_num]} is the correct answer")
    question_num +=1

    