def palindrome(x):
    cleaned=[c.lower() for c in x if c.isalnum()]
    return cleaned==cleaned[::-1]
s=input("请输入内容：").strip()
if palindrome(s):
    print("Yes")
else:
    print("No")