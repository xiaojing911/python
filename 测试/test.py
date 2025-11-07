# 文件数据获取
f = open("D:/python/测试/1960-2019全球GDP数据.csv")
gdp_data = f.read()
f.close()

# 数据处理
gdp_data.strip()
print(gdp_data, type(gdp_data))