print("请输入你的成绩：")
num=int(input())
if 0<=num<=100:
    if num>=90:
     print("A")
    elif 80<=num<=89:
     print("B")
    elif 70<=num<=79:
     print("C")
    elif 60<=num<=69:
     print("D")
    else:
     print("F")
else:
    print("输入内容不对，请重新输入。")