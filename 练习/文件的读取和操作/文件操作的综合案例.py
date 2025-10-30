with open("bill.txt", "r", encoding="UTF-8")as f:
    for w in f.readlines():
        bill_list = w.strip()
        if bill_list.split(",")[4] == "测试":
            continue
        else:
            with open("bill.txt.bak", "a", encoding="UTF-8")as b:
                b.write(w)