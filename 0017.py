t=('周杰轮',11,['football','music'])
index1=t.index(11)
print(f"其年龄所在的下标位置：{index1}")
index2=t.index('周杰轮')
print(f"学生的姓名的下标位置：{index2}")
del t[2][0]
t[2].append('coding')

print(t)