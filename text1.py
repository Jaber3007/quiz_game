question_list = [("What is the best football team in the world?",["Real Madrid","Barcelona","Bayern"],"B"),
                 ("Who is the best football player in the world?",["Messi","ozil","Cr7"],"C"),
                 ("What is the best car in the world?",["Benz","BMW","Ferrari"],"A")
                 ]
option_list = ["A","B","C"]
total_point = 0
point_True = 10
point_False = 3
for question,option,answer in question_list:
    print(question)
    for letter, text in zip(option_list, option):
        print(f"  {letter}) {text}")

    user = input("Please choose your answer: ").upper()
    while user not in option_list:
        print("Sorry, not a valid option. Try again")
        user = input("Please choose your answer: ").upper()
    if user == answer:
        total_point += point_True
    else:
        total_point -= point_False

print(f"totall_point:{total_point}")

