from zoneinfo import ZoneInfo
from datetime import datetime


t_local = ZoneInfo("localtime")
local_now = datetime.now(t_local)

def convert_t(user_input):

    # t_local = ZoneInfo("localtime")
    # local_now = datetime.now(t_local)
    #print (t_amn)

    t_mex = local_now.astimezone(ZoneInfo(user_input))

    #print (t_mex)

    return t_mex.strftime("%Y-%m-%d %H:%M:%S")

#print (convert_t())
