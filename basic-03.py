import math
print("1"+".."*10)
name = "王大明" # str
score = 80 # int
print(type(name))
print(type(score))
print(name + "的成績是" + str(score))

#,
print(name,score)#間格預設空白,結尾換行
print("test1")
print(name,score,sep="&",end="")#間格自訂,結尾不換行
print("test2")
print(name,score,sep="&",end="\n")#間格自訂,結尾換行
print("test3")

#參數格式化:%
#%s ==> str
#%d ==> int
#%f ==> float
#%c ==> char
print("2"+".."*10)
print("%s的成績是%d" % (name,score))
print("PI=%f" % (math.pi))
print("PI=%10.3f" % (math.pi))#10個字元寬度，小數點後3位
print("PI=%-6.0f" % (math.pi))#10個字元寬度，小數點後3位，靠左對齊
print("PI=%.3f" % (math.pi))#10個字元寬度，小數點後3位


#參數格式化:format
print("3"+".."*10)
print("{}的成績是{}".format(name,score))
print("PI={}".format(math.pi))
print("PI={:10.3f}".format(math.pi))
print("PI={:6.0f}".format(math.pi))
print("PI={:.3f}".format(math.pi))

# f-string python3.6以上版本
print("4"+".."*10)
print(f"{name}的成績是{score}")
print(f"PI={math.pi}")
print(f"PI={math.pi:10.3f}")
print(f"PI={math.pi:6.0f}")
print(f"PI={math.pi:.3f}")


