# random 模組
# 模組（模塊） module

# import health
#
# bmi = health.get_bmi(170, 60.5)
# print(bmi)

import random
from random import randint


# num = random.randint(1,3)
# num = random.random()
# print(num * 10) # 0 ~ 0.99999

# 測驗1
def coin_thrower():
    num = random.randint(1,10)
    result = ""

    if num%2 == 0:
        result = "正面"
    else:
        result = "反面"

    print(result)

coin_thrower()

# 列表
# scores = [80, 65, 70.5, "你好", True, 60]
# scores = [80, 65, 70, 80, 38, 60]
# print(scores[0])
# print(scores[-1])
#
# scores.append(90)
# print(scores)

# num = scores.count(80)
# print(num)

# 測驗2
def print_food():
    foods = ["拉麵", "滷肉飯", "鱔魚意麵", "鼎泰豐", "火鍋", "燒烤"]
    num = random.randint(0,5)
    print(f"今晚吃 {foods[num]}")

# print_food()

def input_print_food():
    print("歡迎使用今晚吃什麼")
    food = input("請輸入晚餐選項（中間請用，隔開）\n")
    foods = food.split("，")
    num = random.randint(0, len(foods)-1)
    print(f"今晚吃{foods[num]}")

# input_print_food()

# 巢狀的列表
# 二維列表 用來表示平面上的資訊
# nums = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print(nums[1][1])

# 三維列表
# nums2 = [[[0,1], 2, 3], [4,5,6],[7,8,9]]
# print(nums2[0][0][1])

# 測驗3
def play_srp_game():
    scissor = '''
        _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)
    '''

    rock = '''
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)
    '''

    paper = '''
        _______
    ---'   ____)____
              ______)
              _______)
             _______)
    ---.__________)
    '''

    srp = [scissor, rock, paper]

    your_input = input("請輸入字母 s(剪刀) r(石頭) p(布)\n")

    random_num = random.randint(0, 2)
    random_answer = srp[random_num]

    print("你出")
    if your_input == "s":
        print(scissor)
    elif your_input == "r":
        print(rock)
    elif your_input == "p":
        print(paper)

    print("電腦出")
    print(random_answer)

    result = ""
    if your_input == "s":
        if random_num == 0:
            result = "平手"
        elif random_num == 1:
            result = "你輸了 QQ"
        elif random_num == 2:
            result = "恭喜你贏了！"
    elif your_input == "r":
        if random_num == 0:
            result = "恭喜你贏了！"
        elif random_num == 1:
            result = "平手"
        elif random_num == 2:
            result = "你輸了 QQ"
    elif your_input == "p":
        if random_num == 0:
            result = "你輸了 QQ"
        elif random_num == 1:
            result = "恭喜你贏了！"
        elif random_num == 2:
            result = "平手"
    print(result)

play_srp_game()