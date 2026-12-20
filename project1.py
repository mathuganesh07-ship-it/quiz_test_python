import random
questions =[
    {
        "question": "Which keyword defines a function?",
        "options": ["func", "def", "function", "define"],
        "answer": "def"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "list"],
        "answer": "bool"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#"
    },
    {
        "question": "Which operator is used for exponentiation?",
        "options": ["*", "**", "//", "%"],
        "answer": "**"
    },
    {
        "question": "Which function is used to display output?",
        "options": ["input()", "print()", "output()", "display()"],
        "answer": "print()"
    },
    {
        "question": "Which keyword is used for decision making?",
        "options": ["for", "if", "while", "def"],
        "answer": "if"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["if", "else", "for", "def"],
        "answer": "for"
    },
    {
        "question": "Which method converts a string to uppercase?",
        "options": ["upper()", "lower()", "title()", "capitalize()"],
        "answer": "upper()"
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": "Dictionary"
    },
    {
        "question": "Which keyword creates an define function?",
        "options": ["def", "lambda", "return", "anonymous"],
        "answer": "def"
    },
    {
        "question": "What does len() return?",
        "options": ["Length", "Index", "Value", "Type"],
        "answer": "Length"
    },
    {
        "question": "Which operator checks equality?",
        "options": ["=", "==", "!=", ">"],
        "answer": "=="
    },
    {
        "question": "Which function is used to get user input?",
        "options": ["print()", "input()", "scan()", "read()"],
        "answer": "input()"
    }
]

latest_result = {}

def instructions():

    print("\n========== QUIZ INSTRUCTIONS ==========")
    print("1. Each quiz contains 5 questions.")
    print("2. Each question has 4 options.")
    print("3. Select A, B, C, or D to answer.")
    print("4. Each correct answer earns 1 point.")
    print("5. Incorrect answers earn 0 points.")
    print("6. Each question must be answered.")
    print("7. Final score will be displayed.")
    print("Good luck!")

def start_quiz():
    global latest_result

    score = 0

    selected_questions = random.sample(questions, 5)
    for i in range(len(selected_questions)):
        q = selected_questions[i]

        print("\n========== QUESTION", i + 1, "/ 5 ==========")

        print(q["question"])

        options = q["options"][:]

        random.shuffle(options)

        letters = ["A", "B", "C", "D"]

        for j in range(4):

            print(letters[j] + ". " + options[j])

        while True:
        
                    choice = input("Enter your answer (A/B/C/D): ").upper()
        
                    if choice in letters:
                        break
                    else:
                        print("Invalid choice! Please enter A, B, C or D.")

        selected_answer = options[letters.index(choice)]
        if selected_answer == q["answer"]:
        
            print("Correct Answer!")
            score += 1
        
        else:
        
           print("Incorrect Answer!")
        
        print("Your Answer:", selected_answer)
        print("Correct Answer:", q["answer"])
        print("Current Score:", score, "/", i + 1)

    total = len(selected_questions)

    wrong = total - score

    percentage = (score / total) * 100

    if percentage >= 90:
         grade = "A"
    elif percentage >=80:
         grade = "B"
    elif percentage >= 70:
         grade = "C" 
    elif percentage >=60:
         grade = "D"
    elif percentage >=40:
         grade ="E"
    else:
         grade ="F"

    if percentage >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("\n========== QUIZ RESULT ==========")
    
    print("Total Questions :", total)
    print("Correct Answers :", score)
    print("Wrong Answers   :", wrong)
    print("Final Score     :", score, "/", total)
    print("Percentage      :", percentage, "%")
    print("Grade           :", grade)
    print("Result          :", result)
    
    print("=================================")
    latest_result = {
        "score": score,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "result": result
        }


def view_score():

    if latest_result == {}:

        print("\nNo quiz result available.")
        print("Please start a quiz first.")

    else:

        print("\n========== LATEST QUIZ SCORE ==========")

        print("Score      :", latest_result["score"],
              "/", latest_result["total"])

        print("Percentage :", latest_result["percentage"], "%")

        print("Grade      :", latest_result["grade"])

        print("Result     :", latest_result["result"])

        print("=======================================")


while True:

    print("\n========== PYTHON QUIZ ==========")

    print("1. Start Quiz FOR PYHTON")
    print("2. Instructions")
    print("3. View Score")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        start_quiz()

    elif choice == "2":

        instructions()

    elif choice == "3":

        view_score()

    elif choice == "4":

        print("\nThank you for attending the Python Quiz!")
        print("Keep learning and keep practicing!")

        break

    else:

        print("Invalid choice! Please try again.")


       


        