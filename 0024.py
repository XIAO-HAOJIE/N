fr=open("D:/账单.txt","r",encoding="UTF-8")
fw=open("D:/bill.txt","w",encoding="UTF-8")
for line in fr.readlines():
        if "正式" in line:
            fw.write(line)
fw.flush()
fr.close()
fw.close()