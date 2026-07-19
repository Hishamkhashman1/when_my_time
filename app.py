from zoneinfo import ZoneInfo
from datetime import datetime

t_amn = datetime.now(ZoneInfo("Asia/Amman"))
print (t_amn)

t_mex = t_amn.astimezone(ZoneInfo("America/Merida"))

print (t_mex)

