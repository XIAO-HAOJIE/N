
n=int(input())
students=[]
total_num=0
for _ in range(n):
    name,num=input().split()
    num=int(num)
    students.append((name,num))
    total_num+=num
avg=total_num/n
max_num=max(students[1] for students in students)
min_num=min(students[1] for students in students)
sorted_students=sorted(students,key=lambda x:(-x[1],students.index(x)))
top3=[student[0] for student in sorted_students[:3]]
print(f"平均成绩：{avg:.2f}")
print(f"最高分：{max_num}")
print(f"最低分：{min_num}")
print(f"top3={','.join(top3)}")



