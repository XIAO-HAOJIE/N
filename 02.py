print("请输入想要进行温度转换的数字：")
num=float(input())
result=num*9/5+32
if -273.15<=num<=10**6:
    print(f"温度是：%.1f"%result)
else:
    print("数值超出范围，请重新输入。")