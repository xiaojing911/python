# def sb():
#     a = 30
#     print(a)
#
# sb()
# print(a)

# a = 30
# b = 40
#
# def sb():
#     print(a)
#
# sb()
# print(b)

a = 30
b = 40

def sb():
    global a
    a = 60
    print(a)

sb()
print(a)
print(b)