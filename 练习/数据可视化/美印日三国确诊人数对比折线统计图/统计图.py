# 导管
import json
import pyecharts.charts
from pyecharts.options import TitleOpts, LabelOpts


def xz_json(json_txt):
    f_us = open(json_txt, "r", encoding="UTF-8")
    json_read = f_us.read()
    json_read = json_read[26:-1]
    json_read = json_read[0:-1]
    f_us.close()
    return json_read

# 修正json格式,美国
us = xz_json("D:/python/练习/数据可视化/美印日三国确诊人数对比折线统计图/美国.txt")
# 修正json格式,印度
IN = xz_json("D:/python/练习/数据可视化/美印日三国确诊人数对比折线统计图/印度.txt")
# 修正json格式,日本
jp = xz_json("D:/python/练习/数据可视化/美印日三国确诊人数对比折线统计图/日本.txt")

# json转python字典
us_data = json.loads(us)
IN_data = json.loads(IN)
jp_data = json.loads(jp)

# 获取trend
us_trend = us_data["data"][0]["trend"]
IN_trend = IN_data["data"][0]["trend"]
jp_trend = jp_data["data"][0]["trend"]

# # 折线统计图制作
line = pyecharts.charts.Line()
line.add_xaxis(us_trend["updateDate"][0:315])
line.add_yaxis("美国", us_trend["list"][0]["data"][0:314], label_opts=LabelOpts(is_show=False))
line.add_yaxis("印度", IN_trend["list"][0]["data"][0:314], label_opts=LabelOpts(is_show=False))
line.add_yaxis("日本", jp_trend["list"][0]["data"][0:314], label_opts=LabelOpts(is_show=False))
line.set_global_opts(
    title_opts=TitleOpts(title="2020年美印日三国确诊人数对比", pos_left="center", pos_bottom="1%")
)
line.render()