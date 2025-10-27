my_str = ("huawei")
def for_str():
    for elem in my_str:
        print(elem)

def while_str():
    index = 0
    while index < len(my_str):
        print(my_str[index])
        index += 1

for_str()
while_str()