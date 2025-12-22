# 模組引入 モジュールインポート

# from day10.questions import questions
# 全てインポート。上と同じ。アスタリスクにするとモジュール名を書かなくて済むが、どこのモジュールから引っ張ってきたかわからなくなる。
# from day10.questions import *
# インポートしたモジュールに名称をつける
# from day10.questions import questions as q
# クラスのみインポート
# from day10.questions import Question, QuestionGame

# questions.Question()

# package 套件
# packageを定義するには、必ず同じディレクトリ内にinitファイルを定義する必要がある
# package の中に　packageを定義することができる
# import my_package.question1 as q

# my_packageの中のinit を読み込む
import my_package
# from day2 import height

print(my_package.c)

# tuple 元組
# タプルとリストの違いは、タプルはリストと違って要素を再定義することができない
scores = (20, 20, 40, 50)
print(scores[0])

# TKinter模組(套件)
from tkinter import *

window = Tk()
window.title("第一個圖形程式")
# 寬度x高度
window.geometry("300x300")
# # 最大サイズを固定
# window.maxsize(width="400", height="400")
window.resizable(False, False)
window.config(padx=50, pady=50)
my_label = Label(text="你好嗎", font=("標楷體", 24))
# my_label["text"] = "小白"
my_label.config(text="小白")
# pady=左右の空白、padx=上下の空白
# my_label.pack(side="left", padx=10)

def click():
    # print("按鈕了")
    print(my_entry.get())
    my_label["text"] = "按屁"

my_button = Button(text="按鈕", font=("標楷體", 24), command=click)
# my_button.pack(side="top")
# my_button.pack(pady=10)
# placeではウィジェットの左上の座標を指定できる。中心部の座標にしたい場合はanchorを指定する
# my_button.place(anchor="center", x=200, y=200)
# gridメソッドでは、列と行で相対的な位置を指定できる。以下の状態でrow4を指定した場合、1~3が指定されていないため、効果がない。
# gridメソッドとpackメソッドは違うウィジェットであっても同時に使えない
my_button.grid(row=0, column=0)

my_entry = Entry(width=10)
# my_entry.pack(side="top")

# tkinter  其他元件（その他のウィジェット）
# spinbox
my_spinbox = Spinbox(
    from_=0,
    to=100,
    width=20
)
# my_spinbox.pack(side="top")

# scale
def use_scale(value):
    print(value)
my_scale = Scale(from_=0, to=100, command=use_scale)
# my_scale.pack()

# checkbutton
def use_checkbutton():
    print(check.get())
# tkinterの中のオブジェクトのみ代入可能。tkinterとpythonをつなぐ（整数用）。チェック1なし0
check = IntVar()
my_check = Checkbutton(text="打勾？",
                       variable=check,
                       font=("Terminal", 20),
                       command=use_checkbutton)
# my_check.pack()

# radiobutton
def use_radiobutton():
    print(radio.get())
radio = IntVar()
my_radio1 = Radiobutton(
    text="選擇1",
    value=1,
    variable=radio,
    font=("Terminal", 20),
    command=use_radiobutton
)
my_radio2 = Radiobutton(
    text="選擇2",
    value=2,
    variable=radio,
    font=("Terminal", 20),
    command=use_radiobutton
)
# my_radio1.pack()
# my_radio2.pack()

# アクションを観測し続ける。アプリを表示し続けるために必要。これ以下に書かれたコードはアプリケーション内で実行されない
window.mainloop()
