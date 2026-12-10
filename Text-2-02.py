def c_to_f(celsius):
    fahrenheit = celsius * 1.8 + 32
    return fahrenheit

c_temp = float(input("請輸入攝氏溫度:"))
f_temp = c_to_f(c_temp)
print(f"華氏溫度為: {f_temp}度")