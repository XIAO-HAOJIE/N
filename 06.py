print("请输入你的体重：")
weight=float(input())
print("请输入你的身高：")
height=float(input())
BMI=weight/(height*height)
if BMI < 18.5:
    print(f"BMI={BMI:.2f}")
    print("Underweight")
elif 18.5<= BMI < 25:
    print(f"BMI={BMI:.2f}")
    print("Normal")
elif 25 <= BMI < 30:
    print(f"BMI={BMI:.2f}")
    print("Overweight")
else:
    print(f"BMI={BMI:.2f}")
    print("Obedient")