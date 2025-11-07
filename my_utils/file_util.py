def print_file_info(file_name):
    f = None
    try:
        f = open(file_name, "r", encoding="UTF-8")
        read = f.read()
        print(read)
    except Exception as e:
        print(e)
    finally:
        if f is not None:
            f.close()

def append_to_file(file_name, date):
    with open(file_name, "a", encoding="UTF-8") as f:
        f.write(date)
