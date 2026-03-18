index=0
mylist=[1,2,3,4,5,6,7,8,9,10]
mylist2=list()
while index<len(mylist):
    index+=1
    if index%2>0:
        mylist2.append(mylist[index])
print(f"通过while循环，从列表：{mylist}中取出偶数，组成新列表：{mylist2}")

index=0
mylist=[1,2,3,4,5,6,7,8,9,10]
mylist3=list()
for element in mylist:
    if element%2==0:
        mylist3.append(element)
print(f"通过for循环，从列表：{mylist}中取出偶数，组成新列表：{mylist3}")

