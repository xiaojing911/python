with open("D:/python/笔记/文件操作/world.txt", "r",) as f:
    world = f.read()
    count = world.count("itheima")
    print(count)