from pathlib import Path
import csv, collections, datetime, statistics, math, sys, json
from artifact_tool import Workbook, SpreadsheetFile
P=Path(__file__).resolve().parent; D=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'phase3/data'
def read(n):
 with open(D/(n+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
f=read('FactSales'); products={r['ProductKey']:r for r in read('DimProduct')}; customers={r['CustomerKey']:r for r in read('DimCustomer')}; stores={r['StoreKey']:r for r in read('DimStore')}
for r in f:
 for k in ['EstimatedRevenueUSD','EstimatedCOGSUSD','EstimatedGrossProfitUSD','Quantity']:r[k]=float(r[k])
 r['Month']=r['OrderDate'][:7]; r['Year']=r['OrderDate'][:4]; r['Category']=products[r['ProductKey']]['Category']; r['Country']=customers[r['CustomerKey']]['Country']; r['Channel']=stores[r['StoreKey']]['Channel']
def aggregate(rows,key):
 g=collections.defaultdict(list)
 for r in rows:g[key(r)].append(r)
 return [[k,round(sum(x['EstimatedRevenueUSD'] for x in v),2),round(sum(x['EstimatedCOGSUSD'] for x in v),2),len({x['OrderNumber'] for x in v}),int(sum(x['Quantity'] for x in v)),len({x['CustomerKey'] for x in v})] for k,v in g.items()]
monthly=sorted(aggregate(f,lambda r:r['Month'])); annual=sorted(aggregate(f,lambda r:r['Year'])); cat=sorted(aggregate(f,lambda r:r['Category']),key=lambda x:-x[1]); geo=sorted(aggregate(f,lambda r:r['Country']),key=lambda x:-x[1]); channel=sorted(aggregate(f,lambda r:r['Channel'])); sku=sorted(aggregate(f,lambda r:r['ProductKey']),key=lambda x:-(x[1]-x[2])); sku=[[k+' | '+products[k]['ProductName'],*v] for k,*v in sku]; yoy=sorted(aggregate([r for r in f if r['OrderDate'][5:]<='02-20'],lambda r:r['Year'])); orders=collections.defaultdict(list)
for r in f:orders[r['OrderNumber']].append(r)
deliveries=collections.defaultdict(list)
for k,rs in orders.items():
 if rs[0]['Channel']=='Online':
  days=[int(float(r['DeliveryDays'])) for r in rs if r['DeliveryDays']!=''];
  if days:deliveries[rs[0]['Year']].append(max(days))
delivery=[[y,len(v),round(statistics.mean(v),3),statistics.median(v),max(v),sum(x>7 for x in v)] for y,v in sorted(deliveries.items())]
customer_orders=collections.defaultdict(set)
for r in f:customer_orders[r['CustomerKey']].add(r['OrderNumber'])
frequency=collections.Counter(len(v) for v in customer_orders.values()); repeat=sum(v for k,v in frequency.items() if k>1); total=aggregate(f,lambda r:'All sales')[0]; rev=total[1]; cost=total[2]; profit=rev-cost
assert len(f)==62884 and len(orders)==26326
assert all(abs(sum(r[1] for r in a)-rev)<.1 for a in [monthly,annual,cat,geo,channel,sku])
assert all(abs(sum(r[2] for r in a)-cost)<.1 for a in [monthly,annual,cat,geo,channel,sku])
wb=Workbook.create(); navy='#16324F'; teal='#087F8C'
def sheet(name,title,subtitle,headers,rows):
 s=wb.worksheets.add(name); n=len(headers); end=len(rows)+4; s.get_range_by_indexes(0,0,1,n).merge(); s.get_cell(0,0).values=[[title]]; s.get_range_by_indexes(0,0,1,n).format={'fill':navy,'font':{'bold':True,'color':'#FFFFFF','size':16},'row_height':32}; s.get_range_by_indexes(1,0,1,n).merge(); s.get_cell(1,0).values=[[subtitle]]; s.get_range_by_indexes(1,0,1,n).format={'font':{'color':'#526578','italic':True},'row_height':25}; s.get_range_by_indexes(3,0,1,n).values=[headers]; s.get_range_by_indexes(3,0,1,n).format={'fill':teal,'font':{'bold':True,'color':'#FFFFFF'},'row_height':30,'wrap_text':True}; s.get_range_by_indexes(4,0,len(rows),n).values=rows; s.get_range_by_indexes(0,0,end,n).format.column_width=19; s.get_range('A1:A300').format.column_width=32; s.freeze_panes.freeze_rows(4); return s
headers=['Group','Est. revenue USD','Est. COGS USD','Orders','Units','Customers','Est. gross profit','Gross margin','Revenue share']
summary=sheet('Overview','Retail intelligence | Exploratory analysis','Source: Phase 3 processed CSVs • 2016-01-01 to 2021-02-20',['Metric','Value','Interpretation'],[['Estimated revenue',rev,'List price × quantity'],['Estimated COGS',cost,'Unit cost × quantity'],['Estimated gross profit',None,'Revenue less COGS'],['Gross margin',None,'Gross profit / revenue'],['Orders',len(orders),'Distinct order numbers'],['Buying customers',len(customer_orders),'Distinct purchasing customers'],['Repeat customers',repeat,'At least two distinct orders'],['Repeat purchase share',None,'Observed lifetime, not cohort retention']]); summary.get_range('C1:C20').format.column_width=48; summary.get_range('B7').formulas=[['=B5-B6']]; summary.get_range('B8').formulas=[['=B7/B5']]; summary.get_range('B12').formulas=[['=B11/B10']]; summary.get_range('B5:B7').set_number_format('$#,##0.00'); summary.get_range('B8').set_number_format('0.0%'); summary.get_range('B12').set_number_format('0.0%')
for name,rows,sub in [('Monthly',monthly,'February 2021 is partial; do not compare with a full month.'),('Annual',annual,'2021 is partial; use matched YTD sheet for comparison.'),('Matched YTD',yoy,'1 January to 20 February inclusive, every year.'),('Categories',cat,'Ranked by estimated revenue.'),('Customer markets',geo,'Geography refers to customer country, not store country.'),('Channels',channel,'Channel is based on store dimension.'),('Products',sku[:100],'Ranked by estimated gross profit; top 100 sold SKUs; share is within displayed subset.')]:
 s=sheet(name,name+' | Performance',sub,headers,[r+[None,None,None] for r in rows]); end=len(rows)+4
 s.get_range(f'G5:I{end}').formulas=[[f'=B{i}-C{i}',f'=IF(B{i}=0,0,G{i}/B{i})',f'=B{i}/SUM($B$5:$B${end})'] for i in range(5,end+1)]; s.get_range(f'B5:C{end}').set_number_format('$#,##0.00'); s.get_range(f'G5:G{end}').set_number_format('$#,##0.00'); s.get_range(f'H5:I{end}').set_number_format('0.0%'); s.get_range(f'D5:F{end}').set_number_format('#,##0');
 if name=='Products':s.get_range('A1:A300').format.column_width=66
 if name in ['Monthly','Categories','Matched YTD']:
  ch=s.charts.add('line' if name=='Monthly' else 'bar',s.get_range(f'A4:B{end}'));ch.title_text='Estimated revenue (USD)';ch.has_legend=False;ch.set_position('K4','T20')
s=sheet('Delivery','Online fulfilment | Order level','Maximum line delivery duration per order; 7 days is illustrative, not an SLA.',['Year','Online orders','Mean days','Median days','Maximum days','Orders > 7 days','Share > 7 days'],[r+[None] for r in delivery]); s.get_range(f'G5:G{len(delivery)+4}').formulas=[[f'=F{i}/B{i}'] for i in range(5,len(delivery)+5)];s.get_range(f'G5:G{len(delivery)+4}').set_number_format('0.0%')
s=sheet('Customer frequency','Customer purchasing frequency','Observed distinct orders per purchasing customer; not a retention rate.',['Orders per customer','Customers','Share'],[[k,v,None] for k,v in sorted(frequency.items())]); end=len(frequency)+4;s.get_range(f'C5:C{end}').formulas=[[f'=B{i}/SUM($B$5:$B${end})'] for i in range(5,end+1)];s.get_range(f'C5:C{end}').set_number_format('0.0%')
# Additional diagnostic: exact additive revenue bridge for 2019 vs 2020, using aggregate units and realised list-price mix.
a,b=[next(r for r in annual if r[0]==y) for y in ['2019','2020']]; p0=a[1]/a[4]; p1=b[1]/b[4]; bridge=[['2019 revenue',a[1]],['Volume effect',(b[4]-a[4])*p0],['Average price / mix effect',b[4]*(p1-p0)],['2020 revenue',b[1]]];assert abs(sum(x[1] for x in bridge[:3])-b[1])<.01
s=sheet('Revenue bridge','2019 to 2020 | Revenue movement','Sequential decomposition; average unit revenue captures product mix, not causal price change.',['Component','USD'],bridge);s.get_range('B5:B8').set_number_format('$#,##0.00');s.get_range('B9').formulas=[['=SUM(B5:B7)-B8']];s.get_range('A9').values=[['Reconciliation difference']]
print(wb.inspect({'kind':'table','range':'Overview!A4:C12','include':'values,formulas','table_max_rows':9,'table_max_cols':3}).ndjson)
print(wb.inspect({'kind':'match','search_term':'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A','options':{'use_regex':True,'max_results':10}}).ndjson)
wb.render({'sheet_name':'Overview','range':'A1:C12','scale':1.2}).save(str(P/'overview.png'));SpreadsheetFile.export_xlsx(wb).save(str(P/'Retail_EDA.xlsx'))
metrics={'total':total,'annual':annual,'monthly':monthly,'category':cat,'geo':geo,'channel':channel,'ytd':yoy,'delivery':delivery,'repeat':repeat,'buying':len(customer_orders),'bridge':bridge,'top_product':sku[0],'sku_count':len(sku),'top_20pct_profit_share':sum(r[1]-r[2] for r in sku[:math.ceil(len(sku)*.2)])/profit};(P/'metrics.json').write_text(json.dumps(metrics,indent=2));print(json.dumps({k:v for k,v in metrics.items() if k!='monthly'},indent=1))
