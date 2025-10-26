# 資料型態 類別 class、物件 object、屬性 attribute
# 初始函式 __init__

class Phone:
    # pass # 現在沒設定任何的東西
    def __init__(self, number, price, waterproof): # 每一個物件被創建的時候,被呼叫 # self代表的是呼叫初始函式的物件
        self.number = number # 設定屬性
        self.price = price
        self.waterproof = waterproof

phone1 = Phone("123456789", 8000, True) # 創建物件
phone1.year = 2018
phone1.number = "8787"
print(phone1.number)

# def aa():
#     pass
#
# aa()