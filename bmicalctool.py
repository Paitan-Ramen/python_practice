# health.pyのメソッドをインポートする
# windowとラベルとテキストボックスとボタンをtkインターで生成して、グリッドで表示位置を指定する
# 身長と体重をテキストボックスに入力したら、テキストボックスの下部に計算結果が表示される

from tkinter import *
from health import *

window = Tk()
window.title("BMI計算器")
window.geometry("320x300")
window.resizable(False, False)
window.config(padx=50, pady=50)

def create_label(text):
    return Label(text=text, font=("標楷體", 24))

# ラベル
label_height = create_label("身高")
label_weight = create_label("體重")
label_cm = create_label("公分")
label_kg = create_label("公斤")
label_result = create_label("您的BMI:0")

# テキストボックス
entry_height = Entry(width=10)
entry_weight = Entry(width=10)

# テキストボックスの値を読み取り、bmiを計算してラベルを更新
def calc_bmi():
    # Entryウィジェットは入力された値を文字列として読み取る
    height = float(entry_height.get())
    weight = float(entry_weight.get())
    # import healthと書くと、health内のプログラムが全て実行されてしまう？
    bmi = get_bmi(height, weight)
    label_result["text"] = f"您的BMI:{bmi}"

# ボタン
button_calc = Button(text="計算", font=("標楷體", 24), command=calc_bmi)

# 初期表示
label_height.grid(row=0,column=0)
entry_height.grid(row=0,column=1)
label_cm.grid(row=0,column=2)

label_weight.grid(row=1,column=0)
entry_weight.grid(row=1,column=1)
label_kg.grid(row=1,column=2)

label_result.grid(row=2,column=1)

button_calc.grid(row=3,column=1)

window.mainloop()

