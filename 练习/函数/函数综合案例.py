#全局变量
money = 5000000
name = "huawei-sb"
#函数
def cat_money():
    """
    查询余额
    :return:
    """
    print(f"{name},当前余额还剩{money}")

def deposit(user_money):
    """
    存款
    :param user_money:用户输入金额
    :return:
    """
    global money
    money += user_money
    print(f"{name},存:{user_money},余额:{money}")

def withdrawal(user_money):
    """
    取款
    :param user_money:用户输入金额
    :return:
    """
    global money
    money -= user_money
    print(f"{name},取:{user_money},余额:{money}")

def menu():
    print(f"""{name},欢迎来到ATM操作界面。请选择操作:
1.查询
2.存款
3.取款
4.退出""")
    return input("请输入您的选择:")

#用户输入
user_name = input("名字:")

#判断用户选择
while user_name == name:
    key = int(menu())
    if key == 1:
        cat_money()
    elif key == 2:
        deposit(int(input("存:")))
    elif key == 3:
        withdrawal(int(input("取:")))
    elif key == 4:
        print("感谢你的使用.欢迎下次光临")
        break
    else:
        print("错误,没有此选项")
        break