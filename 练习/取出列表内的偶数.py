nam = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def while_list():
    ou = []
    math = 0

    while math <= 9:
        if nam[math] % 2 == 0:
            ou.append(nam[math])
            math += 1
        else:
            math += 1
    print(ou)

def for_list():
    ou = []

    for element in nam:
        if element % 2 == 0:
            ou.append(element)

    print(ou)

while_list()
for_list()