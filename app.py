from zoneinfo import ZoneInfo
from datetime import datetime


def convert_t(user_input):

    t_amn = datetime.now(ZoneInfo("Asia/Amman"))
    #print (t_amn)

    t_mex = t_amn.astimezone(ZoneInfo(user_input))

    #print (t_mex)

    return t_mex.strftime("%Y-%m-%d %H:%M:%S")

#print (convert_t())
