print("请输入[0,20]以内的阶乘数：")
n=int(input())
factorial=1
if 0<=n<=20:
    for i in range(1,n+1):
        factorial*=i
    print(factorial)
else:
    print("输入的内容不符")