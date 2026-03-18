my_str="itheima itcast boxuegu"
count=my_str.count("it")
print(f"字符串itheima itcast boxuegu中有：{count}个it字符")
my_str2=my_str.replace(" ","|")
print(f"字符串itheima itcast boxuegu,被替换空格后，结束：{my_str2}")
my_str3=my_str2.split("|")
print(f"字符串itheima itcast boxuegu，按照|分隔后，得到：{my_str3}")



