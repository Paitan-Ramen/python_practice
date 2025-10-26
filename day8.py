# 變數作用域
# 函式內部修改全域變數
from random import randint

a = 1
def abc():
    # global a
    # a = 2
    print(f"函式內部：{a}")
    return 2

a = abc()
print(f"函式外部：{a}")

# 迴圈用法 break continue
# highest = 0
# for score in [20, 30, 50, 60, 100, 20, 100, 30]:
#     print(score)
#     if score == 100:
#         height = 100
#         break
#
#     if score > highest:
#         height = score
#
# print("跳出迴圈")
# print(highest)

# i = 1
# while i < 6:
#     if i == 3:
#         i += 1
#         continue
#     print(i)
#     i += 1
#
# print(i)

# 測驗2
print("歡迎來到猜數字遊戲～")
print("謎底為1~100隨機的一個整數（最多5次猜測機會）")
rand_num = randint(1, 100)
for i in range(0, 5):
    print(f"第{i + 1}次猜測")
    input_num = input("請輸入猜測的數字：")

    if not input_num.isdigit(): # 判斷字串是否為整數 回傳不林值
        print("只能輸入整數")
        continue

    input_num = int(input_num)

    if rand_num == input_num:
        print("恭喜你猜對了")
        break
    elif rand_num > input_num:
        print("大一點")
    else:
        print("小一點")

print("你輸了～ 超出猜測次數")
print(f"謎底為{rand_num}")