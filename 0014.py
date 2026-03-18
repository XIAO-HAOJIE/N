money=50000000
print("请输入你的名字：")
name=input()
def query(show_header):
    if show_header:
         print("---------------------查询余额------------------------\n")
    print(f"{name},您好，您的余额剩余：{money}")
def saving(num):
    global money
    money+=num
    print("----------------------存款----------------------------\n"
          f"{name},您好，您存款{money}元成功\n")
    query(False)
def get_money(num):
    global money
    money-=num
    print("----------------------取款----------------------------\n"
          f"{name},您好，您取款{num}元成功\n")
    query(False)
def main():
    print("--------------------主菜单---------------------------\n"
          f"{name},您好，欢迎来到黑马银行ATM，请选择操作：\n"
          "查询余额\t【输入1】\n"
          "存储\t【输入2】\n"
          "取款\t【输入3】\n"
          "退出\t【输入4】\n")
    return input("请输入你的选择：")
while True:
    keyboard_input=main()
    if keyboard_input == "1":
        query(True)
        continue
    elif keyboard_input == "2":
        num=int(input("你想要存多少钱："))
        saving(num)
        continue
    elif keyboard_input == "3":
        num=int(input("你想要取多少钱："))
        get_money(num)
        continue
    else:
        print("程序退出了。")
        break





