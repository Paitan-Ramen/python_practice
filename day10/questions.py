import json
import random

class Question :
    def __init__(self, description, answer):
        self.description = description
        self.answer = answer
        self.result = True

    def ask(self):
        input_answer = input(self.description)
        if input_answer == self.answer:
            print("恭喜你答對")
        else:
            print("答錯了")
            self.result = False

class QuestionGame:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
    # Jsonファイルからランダムに5問問題を選ぶ
    def play(self):
        for i in range(0, 5):
            index = random.randint(0, len(self.questions) - 1)
            print(self.questions[index].get("description"))
            your_answer = input("請輸入你的回答\n")
            answer = self.questions[index].get("answer")
            if your_answer == answer:
                print("恭喜你答對")
                self.score += 1
            else:
                print("答錯了")
            self.questions.pop(index)
        print(f"你的分數是{self.score}")
        self.score = 0
    # Jsonファイルからランダムに入力された数の問題数を選ぶ
    def random_pick(self):
        pick = input("請問你要玩幾題？\n")
        pick_num = int(pick)
        # random.sample(list, 取り出す個数)
        if int(pick_num) > 10:
            print("請輸入1到10之間")
            return
        for i in range(0, pick_num):
            index = random.randint(0, len(self.questions)-1)
            print(self.questions[index].get("description"))
            your_answer = input("請輸入你的回答\n")
            answer = self.questions[index].get("answer")
            if your_answer == answer:
                print("恭喜你答對")
                self.score += 1
            else:
                print("答錯了")
            self.questions.pop(index)
        print(f"你的分數是{self.score}")
        self.score = 0

# メソッドの中身ではなく外側の処理を先に書いた方がイメージしやすい
with open("./questions.json", "r") as f:
    questions = json.loads(f.read())
question_game = QuestionGame(questions)
question_game.play()
question_game.random_pick()