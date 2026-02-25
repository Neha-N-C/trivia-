import random
questions = {"Keyword to create dictionary": "dict",
    "Brackets used in dictionary": "curly",
    "Dictionary stores key-____ pairs": "value",
    "Keys are mutable or immutable": "immutable",
    "Method to get keys": "keys",
    "Method to get values": "values",
    "Method to get key-value pairs": "items",
    "Remove specific key method": "pop",
    "Remove last item method": "popitem",
    "Add or update method": "update",
    "Remove all elements method": "clear",
    "Copy dictionary method": "copy",
    "Dictionary ordering in Python 3.7+": "ordered",
    "Duplicate keys allowed": "no",
    "Duplicate values allowed": "yes",
    "Safe value access method": "get",
    "Check key existence operator": "in",
    "Comprehension keyword": "for",
    "Default return for missing key": "None",
    "Dictionary type": "mapping"
}
def python_trivia():
    questions_list = list(questions.keys())
    total_questions=3
    score = 0
    selected_questions = random.sample(questions_list,total_questions)
    for idx,question in enumerate (selected_questions,start=1): 
        print(f"{idx} .{question}")
        user_answer=input("your answer: ").lower().strip()
        correct_answer = questions[question]

        if user_answer == correct_answer:
            print("correct!\n")
            score+=1
        else:
            print(f"wrong!\n .correct answer is{correct_answer}\n")
    print(f"your score :{score}/{total_questions}")



python_trivia()