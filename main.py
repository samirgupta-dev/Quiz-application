
import random
questions = [
    {"question" : "What is the capital of India?" ,
      "options" : ["Mumbai", "Delhi", "Kolkata", "Chennai"] ,
      "answer"  : "Delhi" 
     } ,

    {
     "question": "Which language is used for AI?",
        "options": ["HTML", "CSS", "Python", "SQL"],
        "answer": "Python"
    }

]



question_no = 0
correct_answers = 0
print("\n Welcome To The Quiz")
while True:
    real_answer = questions[question_no]["answer"]
    print(questions[question_no]["question"])
    option_index = 1
    for options in (questions[question_no]["options"]):
        print(option_index , ")", end= " ")
        print(options)
        option_index += 1
    try:
        answer = int(input("Enter Your Answer: "))
        if 1 <= answer <= len(questions[question_no]["options"]):
            user_answer = questions[question_no]["options"][answer - 1]
        else:
            print("Pls enter a valid option number")
            continue
    except ValueError:
        print("Pls Enter Option number in integer")
    
    else:
        if(user_answer == real_answer):
            print("Congrats.Your answer is correct")
            question_no += 1
            correct_answers += 1
            
        else:
            print("Your answer is incorrect.")
            print(f"The correct answer is {real_answer}")
            question_no +=1

    if(question_no == len(questions)):
        print("Quiz completed")
        print(f"Total score {correct_answers}/{len(questions)}")
        print(f"Result : {(correct_answers/len(questions))*100}")
        choice = input("Would you like to play again?(y/n): ").lower()
        if(choice == "y"):
            question_no = 0
            correct_answers = 0
            random.shuffle(questions)
            continue
        elif(choice == "n"):
            break
                