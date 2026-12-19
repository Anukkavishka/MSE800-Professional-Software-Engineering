import json
from pathlib import Path

class Player:
    def __init__(self, name):
        self.name = name
        self.age = 0
        self.score = 0
        
    def update_score(self, points):
        self.score += points

    def update_age(self, age):
        self.age = age
        
    def display_info(self, number_questions):
        print(f"{self.name} you scored {self.score} out of {number_questions}")

class Questions:
    def __init__(self, questions_file):
        with open(questions_file, "r") as file:
            self.questions = json.load(file)

    def get_questions(self):
        return self.questions

    def check_answer(self, question, answer):
        return answer.strip().lower() == question['answer'].strip().lower()

questions_obj = Questions(Path("c:\\Users\\User\\Desktop\\MSE800\\week5\\questions.json"))
player_name = input("Enter your name: ")
player = Player(player_name)
player_age = int(input("Enter your age: "))
player.update_age(player_age)
selected_level = input("Enter the level you want to play (easy, intermediate): ").strip().lower()
question_count_for_level = len(list(filter(lambda q: q['level'].strip().lower() == selected_level, questions_obj.get_questions())))

for question in questions_obj.get_questions():
    if selected_level and question['level'].strip().lower() != selected_level:
        continue
    print(f"Level: {question['level']}")
    print(f"Question: {question['prompt']}")
    
    answer = input("Your answer: ")
    
    if questions_obj.check_answer(question, answer):
        print("Correct!\n")
        player.update_score(1)
    else:
        print(f"Incorrect. The correct answer is {question['answer']}\n")
print("Quiz finished!")

player.display_info(question_count_for_level)