# 資料型態 類別 class、物件 object、屬性 attribute
# 初始函式 __init__
# 類別裡面的函式

class Phone:
    # pass # 用pass來表示現在沒設定任何的東西
    def __init__(self, number, price, waterproof, power): # 每一個物件被創建的時候,被呼叫 # self代表的是呼叫初始函式的物件
        print("初始函式")
        self.number = number # 設定屬性
        self.price = price
        self.waterproof = waterproof
        self.power = power
    def play(self, num):
        self.power -= num
        if self.power <= 0:
            self.power = 0

phone1 = Phone("123456789", 8000, True, 60) # 創建物件
phone1.year = 2018
phone1.number = "8787"
print(phone1.number)
phone1.play(70)
print(phone1.power)

# 測驗1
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

# 測驗2
class QuestionGame:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
    def play(self):
        for question in self.questions:
            question.ask()
            if question.result:
                self.score+=1
        print(f"你的分數是{self.score}")

question1 = Question("請問1+1=?\n(a)2\n(b)3\n(c)4\n", "a")
question2 = Question("請問2+2=?\n(a)2\n(b)3\n(c)4\n", "c")
question3 = Question("請問3+3=?\n(a)2\n(b)6\n(c)4\n", "b")

questions = [question1, question2, question3] # list()は__iter__が定義されていないとオブジェクトを引数に渡せない。
question_game = QuestionGame(questions)
question_game.play()

