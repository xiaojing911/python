#导包
from pyecharts.charts import Bar, Timeline
from pyecharts.options import LabelOpts, TitleOpts

# 文件数据获取
f = open("D:/python/练习/数据可视化/1960-2019全球GDP数据/1960-2019全球GDP数据.csv", "r", encoding="GB2312")
gdp_data = f.readlines()
f.close()

# 数据处理
del gdp_data[0]

# 数据处理成字典
gdp_dict = {}
for line in gdp_data:
    line = line.split(",")
    year = int(line[0])
    country = line[1]
    gdp = float(line[2])

    if year not in gdp_dict:
        gdp_dict[year] = []
        gdp_dict[year].append([country, gdp])
    else:
        gdp_dict[year].append([country, gdp])

gpt_year = sorted(gdp_dict.keys())
timeline = Timeline()
for year in gdp_dict:
    gdp_dict[year].sort(key=lambda element: element[1], reverse=True)
    # 取出本年份前八名国家
    year_data = gdp_dict[year][0:8]
    x_date = []
    y_date = []
    for country_gdp in year_data:
        x_date.append(country_gdp[0]) # x轴添加国家
        y_date.append(country_gdp[1] / 100000000) # y轴添加gdp

    # 构建柱状图
    bar_gdp = Bar()
    bar_gdp.add_xaxis(x_date[::-1])
    bar_gdp.add_yaxis("GDP(亿)", y_date[::-1], label_opts=LabelOpts(position="right"))
    bar_gdp.reversal_axis()
    bar_gdp.set_global_opts(
        title_opts=TitleOpts(title=f"{year}年全球前8GDP数据")
    )

    timeline.add(bar_gdp, str(year))

timeline.add_schema(
    play_interval=1000,
    is_timeline_show=True,
    is_auto_play=True,
    is_loop_play=False
)

timeline.render()