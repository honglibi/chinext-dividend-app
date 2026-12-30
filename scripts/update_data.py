import urllib.request, json, datetime, os
def get(url,ref=None):
    h={'User-Agent':'Mozilla/5.0'}
    if ref: h['Referer']=ref
    return urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=30).read().decode('utf-8','ignore')
end=datetime.date.today(); start=end-datetime.timedelta(days=3800)
d=json.loads(get(f"https://www.csindex.com.cn/csindex-home/perf/index-perf?indexCode=000922&startDate={start:%Y%m%d}&endDate={end:%Y%m%d}"))
div={r['tradeDate'][:4]+'-'+r['tradeDate'][4:6]+'-'+r['tradeDate'][6:]:(r['close'],r['changePct']) for r in d['data']}
k=json.loads(get("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol=sz399006&scale=240&ma=no&datalen=2600",'https://finance.sina.com.cn'))
cy={r['day']:float(r['close']) for r in k}
dates=sorted(set(cy)&set(div))
rows=[]
for i,dt in enumerate(dates):
    ratio=cy[dt]/div[dt][0]
    prev=cy[dates[i-1]]/div[dates[i-1]][0] if i else ratio
    rows.append({'date':dt,'chinext':round(cy[dt],2),'dividend':round(div[dt][0],2),'ratio':round(ratio,4),'change_pct':round((ratio/prev-1)*100,2)})
out={'updated':dates[-1],'rows':rows}
path=os.path.join(os.path.dirname(__file__),'..','data.json')
json.dump(out,open(path,'w'),ensure_ascii=False)
print(dates[-1],rows[-1],len(rows))
