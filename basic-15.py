print(".........1.........")
for num in range(1,11):
    if(num==3):
        break # 跳出迴圈
    print(num)
###########################
print(".........2.........")
for num in range(1,11):
    if(num==3):
        continue # 跳過本次迴圈，繼續下一次迴圈
    print(num)