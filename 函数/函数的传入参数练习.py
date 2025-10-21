#温度检测函数
def temp(c):
    if c > 37 and c < 38:
        print("体温正常")
    else:
        print("体温过高")



C = float(input("体温"))
temp(C)