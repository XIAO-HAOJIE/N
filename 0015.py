my_list=[21,25,21,23,22,20]
my_list.append(31)
my2_list=[19,33,30]
my_list.extend(my2_list)
print(my_list)
print(my_list[0])
print(my_list[-1])
index=my_list.index(31)
print(f"31在列表中的下标位置：{index}")



