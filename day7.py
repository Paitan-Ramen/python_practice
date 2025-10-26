# 字典
# eng_dic = {"貓":"cat", "香蕉":"banana"}
# eng_dic["貓"] = "你好"
# eng_dic["魚"] = "fish"
# print(eng_dic)
#
# for key in eng_dic:
#     # print(key) # 去出鍵
#     print(eng_dic[key])
from random import randint

# 測驗1
# customer_spending = {
# 	"小白": 2000,
#     "小黑": 3000,
#     "小黃": 12000,
#     "小綠": 15000,
#     "小灰": 8000
# }
#
# # 消費 >= 10000 VIP
#
# for key in customer_spending:
#     if customer_spending[key] >= 10000:
#         customer_spending[key] = "VIP"
#     else:
#         customer_spending[key] = "一般客戶"

# print(customer_spending)

# students = {
#     "name" : ["小白", "小黑"],
#     "age" : {
#         "小白":23,
#         "小黑":25
#     }
# }
#
# print(list(students.keys())[0])
#
# students_list = [
#     {
#         "name":"小黑",
#         "age":25
#      },
#     {
#         "name":"小綠",
#         "age":30
#     }
# ]

# 測驗2
# students = {
#     "小白": {
#         "age": 23,
#         "height": 170.5,
#         "weight": 60
#     },
#     "小黃": {
#         "age": 30,
#         "height": 160.5,
#         "weight": 38
#     },
#     "小綠": {
#         "age": 15,
#         "height": 160.5,
#         "weight": 38
#     }
# }
#
# students_list = list(students)
# rand_num = randint(0, len(students_list) - 1)
# keyname = students_list[rand_num]
# print(f"抽到的是{students_list[rand_num]}")
# print(f"年紀:{students[keyname]['age']}")
# print(f"身高:{students[keyname]['height']}")
# print(f"體重:{students[keyname]['weight']}")

# 測試3
eng_dic = {
    "蘋果": "apple",
    "香蕉": "banana",
    "貓": "cat",
    "狗": "dog",
    "蛋": "egg",
    "食物": "food",
    "遊戲": "game",
    "手": "hand",
    "冰": "ice",
    "果醬": "jam",
    "國王": "king",
    "標籤": "label",
    "郵件": "mail",
    "脖子": "neck",
    "油": "oil",
    "豬": "pig",
    "皇后": "queen"
}

correct = 0

questions_num = int(input("請問要練習幾題？\n"))
for i in range(0, questions_num):
    print(f"第{i + 1}題")

    eng_dic_list = list(eng_dic)
    question = eng_dic_list[randint(0, len(eng_dic_list) - 1)]

    answer = input(f"請問{question}的英文是：")

    if answer == eng_dic[question]:
        print("恭喜答對")
        correct += 1
    else:
        print(f"答錯了～ 答案為：{eng_dic[question]}")

print(f"總共{questions_num}題 答對了{correct}題")

