print("欢迎来到黑马儿童游乐场，儿童免费，成人收费。")
print("请输入你的年龄：")
age=int(input())
if int(age)>=18:
    print("您已成年，游玩需要补票10元。")
    print("祝您游玩愉快。")
elif int(age)<18:
    print("您还未成年，游玩不需要补票，可以免费游玩。")
    print("祝您游玩愉快。")



