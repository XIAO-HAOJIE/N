num=10
if int(input("请猜一个数字：")) == num:
    print("恭喜你第一次就猜对了。")
elif int(input("猜错了，再猜一次：")) == num:
    print("猜对了。")
elif int(input("猜错了，再猜最后一次：")) == num:
    print("恭喜，最后一次机会被你猜对了。")
else:
    print("Sorry,猜错了，我想的是：10")

