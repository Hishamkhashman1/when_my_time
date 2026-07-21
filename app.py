from zoneinfo import ZoneInfo
from datetime import datetime
from interface import get_text

def convert_t():
    required_zone = str(get_text)
    t_amn = datetime.now(ZoneInfo("Asia/Amman"))
    #print (t_amn)

    t_mex = t_amn.astimezone(ZoneInfo(required_zone))

    #print (t_mex)

    return t_mex.strftime("%Y-%m-%d %H:%M:%S")

#print (convert_t())

