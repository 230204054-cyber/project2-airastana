"""Downloads METAR reports (Iowa State University, IEM ASOS archive) -> data_raw.csv. Run once, 1 Dec 2026."""
import time, urllib.request, io, pandas as pd
BASE="https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?"
F="tmpf,dwpf,relh,drct,sknt,alti,vsby,skyc1,skyl1,wxcodes,metar"
out=[]
for st in ("UAAA","UACC"):
    for y in range(2021,2026):
        u=(BASE+f"station={st}&data={F.replace(',','&data=')}&year1={y}&month1=10&day1=31&year2={y+1}&month2=3&day2=2"
           "&tz=Etc/UTC&format=onlycomma&latlon=no&elev=no&missing=M&trace=T&direct=no&report_type=3&report_type=4")
        for k in range(4):
            try:
                t=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python-urllib"}),timeout=120).read().decode(); break
            except Exception as e:
                print("retry",e); time.sleep(10)
        d=pd.read_csv(io.StringIO(t),dtype=str); print(st,y,len(d)); out.append(d); time.sleep(3)
pd.concat(out).to_csv("data_raw.csv",index=False)
