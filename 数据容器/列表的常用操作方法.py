# #查找元素在列表内的下班索引
# name = ["huawei", "xiaomi", "apple"]
# index = name.index("huawei")
# print(index)

# #修改特定下标索引值
# name = ["huawei", "xiaomi", "apple"]
# name[1]="华为"
# print(name[1])

# #在指定下标位置插入新元素
# name = ["huawei", "xiaomi", "apple"]
# name.insert(1, "遥遥领先")
# print(name)

# 列表尾部追加单个元素
# name = ["huawei", "xiaomi", "apple"]
# name.append("sb")
# print(name)

# 列表尾部追加一批元素
# name = ["huawei", "xiaomi", "apple"]
# name.extend(["vivo","oppo"])
# print(name)

# 除指定下标索引的元素
# 语法1
# name = ["huawei", "xiaomi", "apple"]
# del name[2]
# print(name)
# 语法2 移除元素并作为返回值得到
# name = ["huawei", "xiaomi", "apple"]
# name_1 = name.pop(2)
# print(name)
# print(name_1)

# 删除某元素在列表中的第一个匹配项
# name = ["huawei", "xiaomi", "apple", "huawei", "xiaomi", "apple"]
# name.remove("apple")
# print(name)

# 清空列表
# name = ["huawei", "xiaomi", "apple"]
# name.clear()
# print(name, type(name))

# 统计列表内某元素的数量
# name = ["huawei", "xiaomi", "apple", "huawei", "xiaomi", "apple", "huawei", "xiaomi", "apple"]
# name_math = name.count("huawei")
# print(name_math)

# 统计列表中全部的元素的数量
# name = ["huawei", "xiaomi", "apple"]
# name_len = len(name)
# print(name_len)