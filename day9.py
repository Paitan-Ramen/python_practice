# 讀取、寫入 檔案

# r 讀取
# file = open("./day9/123.txt", "r")
# print(file.read()) # 檔案的東西都讀取出來
# print(file.readline()) # 都取一行
# for line in file:
#     print(line)

# w 覆寫
# file = open("./day9/123.txt", "w")
# file.write("hello")

# a 在原先資料後面再寫東西
# file = open("./day9/123.txt", "a", encoding="utf-8")
# file.write("\n小白") # 預設的編碼模式不支援中文
# file.close() # 需要關閉,否則浪費電腦資源

# 自動關閉（確実にファイルを閉じる）
# with open("./day9/123.txt", "a", encoding="utf-8") as file:
#     file.write("\n小白")

# 測驗1
# with open("./day9/123.txt", "r") as file:
#     total = 0
#     for line in file:
#         total += int(line)
#     print(total)

# 絕對路徑 相對路徑
# 絕對路徑 從電腦最初始的位置開始寫 /Users/ayano/PycharmProjects/python_sample/python_practice/day9.py
# 相對路徑 根據目前程式的位置做延伸 ./day9/123.txt

# json模組
import json
from contextlib import nullcontext

# password = {
#     "account" : "12345678",
#     "password" : "123"
# }
# password = [1, 2, 3, 4, 5]

# with open("./day9/password.json", "w") as f:
#     f.write(json.dumps(password, indent=4)) # 把字典轉換成json格式的字串 第二參數 縮排字數

# with open("./day9/password.txt", "r") as f:
#     x = json.loads(f.read()) # 把讀取的資料轉換回字典
#     print(x["account"])
#     print(x["password"])

# 測驗2
print("歡迎使用密碼管理器～")
while True:
    choice = input("請問要使用什麼功能呢？（r查詢 a新增 q離開）")
    if choice == "r":
        account_name = input("請輸入帳號名稱：")
        with open("./day9/password.json", "r") as f:
            passwords = {}
            passwords_str = f.read()

            # 如果讀取空的json檔案，會出錯
            if not passwords_str == "":
                passwords = json.loads(passwords_str)

            if not account_name in passwords.keys():
                print("無此帳號")
            else:
                print(f"帳號：{passwords[account_name]['id']}，密碼：{passwords[account_name]['password']}")
    elif choice == "a":
        account_name = input("請輸入帳號名稱：")
        account_id = input("請輸入帳號：")
        password = input("請輸入密碼：")
        is_exist = False
        passwords = None
        with open("./day9/password.json", "r") as f:
            # 如果讀取空的json檔案，會出錯
            passwords = {}
            passwords_str = f.read()

            # 如果讀取空的json檔案，會出錯
            if not passwords_str == "":
                passwords = json.loads(passwords_str) # json -> dict

            # if account_name in passwords.key() # 如果key裡面有account_name的話回傳True
            for key in passwords:
                if account_name == key:
                    print("已有此帳號名稱")
                    is_exist = True
                break
        if not is_exist:
            with open("./day9/password.json", "w", encoding="utf-8") as f:
                # 先讀取json檔案，增加字典資料，再覆寫 不能a模式直接後面再寫
                passwords[account_name] = {
                    "id": account_id,
                    "password": password
                }
                f.write(json.dumps(passwords, indent=4))
                print("新增成功～")
    else:
        break
