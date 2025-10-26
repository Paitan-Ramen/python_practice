# 資料型態

# 字串
#print("你好Tarou"[2])
#name = "你好Tarou"
#print(name[2])

# 整數
# print(1_000_000)

# 轉換資料型態
# num1 = int(input("請輸入數字1："))
# num2 = int(input("請輸入數字2："))
# print(type(num1))
# print(type(num2))
# print(num1 + num2)

# 測驗1
# num = input("請輸入一個兩位數數字：")
# print(int(num[0]) + int(num[1]))

# 一些字串用法
# print('我今年"25"歲')
# print("我今年\"25\"歲")

# print("大家好我是小白\n今天天氣真好")
# input("請輸入您的名字\n")

# age = 25
# height = 170.5
# is_male = True

# print("小白今年" + str(age) + "歲，身高" + str(height) + "，是否男性：" + str(is_male))
# f-string
# print(f"小白今年{age}歲，身高{height}，是否男性：{is_male}")

# 運算符號、數字用法
# print(6/2)
# print(6//2) # 整數除法
# print(6*2)
# print(6**2) # 次方
#
# print(6+(3-7)*3+2**3)
#
# print(round(4/3, 2))
#
# num = 10
# num *= 3
# print(num)

# 測驗2
height = float(input("請輸入您的身高（公分）：\n"))
weight = float(input("請輸入您的體重（公斤）：\n"))
bmi = round(weight / (height/100)**2, 1)
print(f"您的BMI是{bmi}")
