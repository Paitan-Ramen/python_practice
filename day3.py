# if語句
# is_rainy = True
# if is_rainy:
#     print("我就開車去上班")
# else:
#     print("我就走路去上班")
from email.quoprimime import header_length

# score = 60
# if score > 60:
#     print("今天準備吃好料")
# else:
#     print("你今天準備罰跪")

# name = "林鮭魚"
# if name == "林鮭魚":
#     print("鮭魚免費吃到飽")
# else:
#     print("請付錢")

# 測驗1
# num = int(input("請輸入一個整數\n"))
# is_odd = num % 2 == 1
# if is_odd:
#     print("奇數")
# else:
#     print("偶數")

# 否則如果
# score = 100
# cheat = True
# if score>90:
#     if cheat:
#         print("作弊不給錢")
#     else:
#         print("我就給你100元")
# elif score>80:
#     print("我就給你50元")
# elif score>70:
#     print("我就給你30元")
# else:
#     print("你給我100元")

# 測驗3
# height = float(input("請輸入您的身高（公分）：\n"))
# weight = float(input("請輸入您的體重（公斤）：\n"))
# bmi = round(weight / (height/100)**2, 1)
# health = ""
# if bmi >= 35:
#     health = "重度肥胖"
# elif bmi >= 30:
#     health = "中度肥胖"
# elif bmi >= 27:
#     health = "輕度肥胖"
# elif bmi >= 24:
#     health = "輕度肥胖"
# elif bmi>= 18.5:
#     health = "正常體位"
# else:
#     health = "體重過輕"
#
# print(f"您的BMI是{bmi}({health})")

# 邏輯運算
# and 且、or 或、not 相反
# score1 = 80
# score2 = 90
# if score1 == 100 or score2 == 100:
#     print("我給你100元")
#     print("我帶你出去玩")

# score = 10
# if not score == 100:
#     print("你給我100分")

# 測驗4
print("歡迎使用拉麵點餐機～")
print("(1)鹽味拉麵 $220")
print("(2)醬油拉麵 $240")
print("(3)豚骨拉麵 $280")
taste = input("請選擇拉麵口味（輸入1 or 2 or 3）\n")

total = 0
sale_str = ""
print_str = ""

if taste == "1":
    total += 220

    add_noodle = input("是否加大、豚骨口味+$50、其他+$30（輸入：Y or N）\n")
    if add_noodle == "Y":
        add_noodle = True
    elif add_noodle == "N":
        add_noodle = False
    else:
        add_noodle = False

    add_egg = input("是否加溏心蛋+$30（輸入：Y or N）\n")
    if add_egg == "Y":
        add_egg = True
    elif add_egg == "N":
        add_egg = False
    else:
        add_egg = False

    add_pork = input("是否加叉燒+$60（輸入：Y or N）\n")
    if add_pork == "Y":
        add_pork = True
    elif add_pork == "N":
        add_pork = False
    else:
        add_pork = False

    if add_noodle:
        total += 30
    if add_egg:
        total += 30
    if add_pork:
        total += 60
    if add_noodle and add_egg and add_pork:
        total -= 20
        sale_str = "加好加滿折價$20，"

    print_str = f"{sale_str}總金額${total}，感謝您的光臨"

elif taste == "2":
    total += 240

    add_noodle = input("是否加大、豚骨口味+$50、其他+$30（輸入：Y or N）\n")
    if add_noodle == "Y":
        add_noodle = True
    elif add_noodle == "N":
        add_noodle = False
    else:
        add_noodle = False

    add_egg = input("是否加溏心蛋+$30（輸入：Y or N）\n")
    if add_egg == "Y":
        add_egg = True
    elif add_egg == "N":
        add_egg = False
    else:
        add_egg = False

    add_pork = input("是否加叉燒+$60（輸入：Y or N）\n")
    if add_pork == "Y":
        add_pork = True
    elif add_pork == "N":
        add_pork = False
    else:
        add_pork = False

    if add_noodle:
        total += 30
    if add_egg:
        total += 30
    if add_pork:
        total += 60
    if add_noodle and add_egg and add_pork:
        total -= 20
        sale_str = "加好加滿折價$20，"

    print_str = f"{sale_str}總金額${total}，感謝您的光臨"

elif taste == "3":
    total += 280

    add_noodle = input("是否加大、豚骨口味+$50、其他+$30（輸入：Y or N）\n")
    if add_noodle == "Y":
        add_noodle = True
    elif add_noodle == "N":
        add_noodle = False
    else:
        add_noodle = False

    add_egg = input("是否加溏心蛋+$30（輸入：Y or N）\n")
    if add_egg == "Y":
        add_egg = True
    elif add_egg == "N":
        add_egg = False
    else:
        add_egg = False

    add_pork = input("是否加叉燒+$60（輸入：Y or N）\n")
    if add_pork == "Y":
        add_pork = True
    elif add_pork == "N":
        add_pork = False
    else:
        add_pork = False

    if add_noodle:
        total += 50
    if add_egg:
        total +=30
    if add_pork:
        total += 60
    if add_noodle and add_egg and add_pork:
        total -= 20
        sale_str = "加好加滿折價$20，"
    print_str = f"{sale_str}總金額${total}，感謝您的光臨"
else:
    print_str = "沒有這種口味，請再選口味"

print(print_str)

# if語句裡的邏輯運算寫法 if taste == 3 or taste == 1
