num=100
i=0
for x in range(num):
    print(x)
    if x%2==0:
        i+=1
print(f"1到100（不含100本身）范围内，有{i-1}个偶数")


