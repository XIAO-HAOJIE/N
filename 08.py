import re
text=input("请输入内容：")
words=re.findall(r'[a-zA-Z]+',text.lower())
word_count={}
for word in words:
    word_count[word]=word_count.get(word,0)+1
sorted_word_count=sorted(word_count.items(),key=lambda x:(-x[1],x[0]))
for word,count in sorted_word_count:
    print(f"{word} {count}")