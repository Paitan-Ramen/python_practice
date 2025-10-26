def get_bmi(height, weight):
    bmi = round(weight / (height / 100) ** 2, 1)
    return bmi

def get_bmr(gender, height, weight, age):
    bmr = 0
    if gender == "F":
        bmr = 655 + (9.6 * weight + 1.8 * height - 4.7 * age)
    elif gender == "M":
        bmr = 66 + (13.7 * weight + 5 * height - 6.8 * age)
    bmr = round(bmr, 2)
    return bmr

def get_tdee(gender, height, weight, age, times):
    bmr = get_bmr(gender, height, weight, age)
    tdee = 0
    if times == "1":
        tdee = bmr * 1.2
    elif times == "2":
        tdee = bmr * 1.375
    elif times == "3":
        tdee = bmr * 1.55
    elif times == "4":
        tdee = bmr * 1.725
    elif times == "5":
        tdee = bmr * 1.9
    tdee = round(tdee, 2)
    return tdee

def calc_health():
    print("歡迎使用綜合健康計算機")
    print("(1)計算bmi")
    print("(2)計算基礎代謝率(bmr)")
    print("(3)計算總熱量消耗(tdee)")

    choice = input("請選擇要計算要計算的項目(輸入1 or 2 or 3)")

    if choice != "1" and choice != "2" and choice != "3":
        print("請輸入正確的選項")
        return

    gender = input("請輸入您的性別(F or M)")
    if gender != "F" and gender != "M":
        print("請輸入正確的性別")
        return

    height = float(input("請輸入您的身高(公分)"))
    weight = float(input("請輸入您的體重(公斤)"))
    age = int(input("請輸入您的年齡"))
    # if type(height) != float or type(weight) != float or type(age) != int:
    #     print("身高/體重/年齡 請輸入數字")
    #     return

    if choice == "1":
        bmi = get_bmi(height, weight)
        print(f"您的BMI是{bmi}")
    elif choice == "2":
        bmr = get_bmr(gender, height, weight, age)
        print(f"您的bmr是{bmr}")
    elif choice == "3":
        print("(1)久坐、幾乎沒運動")
        print("(2)每週低強度運動1～3天")
        print("(3)每週中強度運動3～5天")
        print("(4)每週中強度運動6～7天")
        print("(5)勞力密集工作或是每天高強度訓練")
        times = input("請選擇您的運動量(輸入1～5)")

        if not 1 <= int(times) <= 5:
            print("請輸入數字")
            return

        tdee = get_tdee(gender, height, weight, age, times)
        print(f"您的tdee是{tdee}")