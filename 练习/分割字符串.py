user_srt = ("itheima itcast boxuegu")
conet_user_str = user_srt.count("it")
new_user_srt = user_srt.replace(" ", "|")
new_user_srt_list = new_user_srt.split("|")

print(conet_user_str)
print(new_user_srt)
print(new_user_srt_list)