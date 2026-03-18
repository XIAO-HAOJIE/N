print("请输入-10**9到10**9之间的整数：")
num=int(input())
if -10**9<=num<=10**9:
    if num%2==0:
     print("even")
    else:
     print("odd")
else:
    print("请重新输入。")