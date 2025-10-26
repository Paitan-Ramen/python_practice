# import health
import random

# while 迴圈
# name = input("請猜猜我叫什麼名字")
#
# while name != "小白":
#     print("猜錯了 再猜一次")
#     name = input("請猜猜我叫什麼名字")
#
# print("恭喜你猜對了")

# 測驗1
# choice = "y"
# while choice == "y":
#     height = int(input("請輸入您的身高(公分)\n"))
#     weight = int(input("請輸入您的體重(公斤)\n"))
#     bmi = health.get_bmi(height, weight)
#     print(f"您的BMI是:{bmi}")
#     choice = input("請問還要再計算嗎？（請輸入y or n）")

# for 迴圈
# for item in "我是小白":
#     print(item)

# for item in ["小白", "小黑", "小綠"]:
#     print("進入迴圈")
#     print(f"你好{item}")
# print("程式結束")

# scores = [80, 60, 50, 30, 100, 80, 50, 100, 30, 50]
# total = 0
# for score in scores:
#     total += score
# print(total)

# 測驗2
# scores_str = input("請輸入學生成績（中間用,隔開）\n")
# scores = scores_str.split(",")
# max = 0
# for score in scores:
#     score = int(score)
#     if score >= max:
#         max = score
#
# print(f"最高分是{max}")

# range() 函式
# for i in range(1, 10, 3): # 1到9 不包含10 間隔3
#     print(i)

# total = 0
# for i in range(1, 51):
#     total += i
#
# print(total)

# 測驗3
# total = 0
# for i in range(0, 101, 2):
#     total += i
#
# print(total)

# 測驗4
letters_upper = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J",
                 "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T",
                 "U", "V", "W", "X", "Y", "Z"]

letters_lower = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
                 "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
                 "u", "v", "w", "x", "y", "z"]

numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "-", "+"]

print("歡迎使用密碼產生器～")
num_of_upper = input("請問需要幾個大寫字母？\n")
num_of_lower = input("請問需要幾個小寫字母？\n")
num_of_number = input("請問需要幾個數字？\n")
num_of_symbol = input("請問需要幾個符號？\n")

password = ""

# 大寫字母
for i in range(0, int(num_of_upper)):
    rand_num = random.randint(0, len(letters_upper) - 1)
    password += letters_upper[rand_num]

# 小寫字母
for i in range(0, int(num_of_lower)):
    rand_num = random.randint(0, len(letters_lower) - 1)
    password += letters_lower[rand_num]

# 數字
for i in range(0, int(num_of_number)):
    rand_num = random.randint(0, len(numbers) - 1)
    password += numbers[rand_num]

# 符號
for i in range(0, int(num_of_symbol)):
    rand_num = random.randint(0, len(symbols) - 1)
    password += symbols[rand_num]

# 打亂順序
# 轉換成列表
password_list = list(password)
random.shuffle(password_list)
print(password_list)
# password = "".join(password_list)

password_str = ""
for char in password_list:
    password_str += char

print(password_str)
