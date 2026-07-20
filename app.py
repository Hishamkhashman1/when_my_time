from zoneinfo import ZoneInfo
from datetime import datetime


def convert_t():
    t_amn = datetime.now(ZoneInfo("Asia/Amman"))
    #print (t_amn)

    t_mex = t_amn.astimezone(ZoneInfo("America/Merida"))

    #print (t_mex)

    return t_mex.strftime("%Y-%m-%d %H:%M:%S")

#print (convert_t())

