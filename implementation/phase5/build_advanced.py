import csv, collections as C, datetime as dt, pathlib, math, json
from artifact_tool import Workbook, SpreadsheetFile
ROOT=pathlib.Path(__file__).resolve().parent
DATA=ROOT.parent/'phase2/data/processed'
def read(n):
 with open(DATA/(n+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
sales=read('FactSales'); products={r['ProductKey']:r for r in read('DimProduct')}; stores={r['StoreKey']:r for r in read('DimStore')}
cut=max(r['OrderDate'] for r in sales); cutoff=dt.date.fromisoformat(cut)
customers=C.defaultdict(lambda:[set(),'',0.,0.]); prod=C.defaultdict(lambda:[0.,0.,0]); store=C.defaultdict(lambda:[0.,0.,set()]); cat=C.defaultdict(lambda:[0.,0.,0]); months=C.defaultdict(set); first={}
for r in sales:
 k=r['CustomerKey']; d=r['OrderDate']; o=r['OrderNumber']; rev=float(r['EstimatedRevenueUSD']); cost=float(r['EstimatedCOGSUSD']); q=int(r['Quantity']); p=r['ProductKey']; s=r['StoreKey']; m=d[:7]
 a=customers[k]; a[0].add(o); a[1]=max(a[1],d); a[2]+=rev; a[3]+=rev-cost
 for a in (prod[p],cat[products[p]['Category']]):a[0]+=rev;a[1]+=cost;a[2]+=q
 if '2019-01-01'<=d<='2019-12-31':
  a=store[s];a[0]+=rev;a[1]+=cost;a[2].add(o)
 months[m].add(k);first[k]=min(first.get(k,m),m)
# tied values use same score; frequency thresholds intentionally business-rule based
rec=[(cutoff-dt.date.fromisoformat(a[1])).days for a in customers.values()]; money=sorted(a[2] for a in customers.values()); rec.sort()
def quant(a,p):
 x=(len(a)-1)*p;i=int(x);return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(x-i)
rt=[quant(rec,p) for p in (.2,.4,.6,.8)]; mt=[quant(money,p) for p in (.2,.4,.6,.8)]
rfm=[]; seg=C.defaultdict(lambda:[0,0.,0.,0]);
for k,(orders,last,revenue,profit) in sorted(customers.items(),key=lambda x:int(x[0])):
 r=(cutoff-dt.date.fromisoformat(last)).days; f=len(orders); rs=5-sum(r>x for x in rt); fs=min(f,5); ms=1+sum(revenue>x for x in mt)
 label='Champions' if rs>=4 and fs>=3 and ms>=4 else 'At risk high value' if rs<=2 and ms>=4 else 'Recent single order' if rs>=4 and fs==1 else 'Repeat customers' if fs>=2 else 'Other single order'
 rfm.append([int(k),last,r,f,revenue,profit,rs,fs,ms,label]); a=seg[label];a[0]+=1;a[1]+=revenue;a[2]+=profit;a[3]+=f
coh=C.defaultdict(set)
for k,m in first.items():coh[m].add(k)
def idx(m):return int(m[:4])*12+int(m[5:])-1
cohort=[]
for m,ids in sorted(coh.items()):
 row=[m,len(ids)];
 for n in range(13):
  z=idx(m)+n; target=f'{z//12:04d}-{z%12+1:02d}'
  row.append(len(ids & months[target])/len(ids) if target<cut[:7] else None)
 cohort.append(row)
pareto=[]; total=sum(v[0]-v[1] for v in prod.values()); cumulative=0
for p,v in sorted(prod.items(),key=lambda x: (-(x[1][0]-x[1][1]),int(x[0]))):
 profit=v[0]-v[1];cumulative+=profit;pareto.append([int(p),products[p]['ProductName'],products[p]['Category'],v[0],v[1],profit,cumulative/total])
threshold=next(i+1 for i,r in enumerate(pareto) if r[-1]>=.8)
store_rows=[]
for s,v in sorted(store.items(),key=lambda x:int(x[0])):
 d=stores[s]; area=float(d['SquareMeters']) if d['SquareMeters'] else None
 if d['Channel']=='Physical' and d['OpenDate']<='2019-01-01' and area and area>0:store_rows.append([int(s),d['Country'],d['State'],area,v[0],v[1],len(v[2])])
wb=Workbook.create()
def sheet(name,title,headers,rows,widths=None):
 sh=wb.worksheets.add(name); n=len(headers);sh.get_range_by_indexes(0,0,1,n).merge();sh.get_cell(0,0).values=[[title]];sh.get_range_by_indexes(0,0,1,n).format={'fill':'#15334A','font':{'bold':True,'color':'#FFFFFF','size':14},'row_height':28};sh.get_range_by_indexes(2,0,1,n).values=[headers];sh.get_range_by_indexes(2,0,1,n).format={'fill':'#087F8C','font':{'bold':True,'color':'#FFFFFF'},'row_height':30,'wrap_text':True};sh.get_range_by_indexes(3,0,len(rows),n).values=rows;sh.freeze_panes.freeze_rows(3)
 for i,w in enumerate(widths or [19]*n):sh.get_range_by_indexes(0,i,1,1).format.column_width=w
 return sh
def fmt(sh,col,n,code):sh.get_range(f'{col}4:{col}{n+3}').set_number_format(code)
def formula(sh,col,n,fun):sh.get_range(f'{col}4:{col}{n+3}').formulas=[[fun(i)] for i in range(4,n+4)]
summary=sheet('Overview','PHASE 05 | Advanced commercial analytics',['Metric','Result','Definition'],[['Active customers',len(customers),'Customers with at least one observed order'],['Repeat customers',sum(len(a[0])>=2 for a in customers.values()),'At least two distinct orders'],['Repeat customer share',None,'Repeat customers / active customers'],['Products reaching 80% profit',threshold,'Rank by estimated gross profit'],['Sold products',len(prod),'Distinct sold product keys'],['Share of sold products',None,'Products reaching threshold / sold products'],['Snapshot date',cut,'Last observed order date'],['Store comparison year',2019,'Complete pre-2020 calendar year'],['Total gross profit',total,'All sold products']],[35,22,65]);summary.get_range('B6').formulas=[['=B5/B4']];summary.get_range('B9').formulas=[['=B7/B8']];summary.get_range('B6').set_number_format('0.0%');summary.get_range('B9').set_number_format('0.0%')
ss=sheet('Segments','Customer segments | observed purchase history',['Segment','Customers','Revenue USD','Gross profit USD','Orders','Revenue per customer','Gross margin'],[[k,*v,None,None] for k,v in sorted(seg.items())],[30,16,20,20,16,24,18]);n=len(seg);formula(ss,'F',n,lambda i:f'=C{i}/B{i}');formula(ss,'G',n,lambda i:f'=D{i}/C{i}');
for c in 'CDF':fmt(ss,c,n,'$#,##0.00')
fmt(ss,'G',n,'0.0%'); chart=ss.charts.add('bar',ss.get_range(f'A3:B{n+3}'));chart.title_text='Customers by segment';chart.set_position('I3','P19')
rr=sheet('RFM Detail','Customer RFM | first 100 keys; full CSV supplied',['CustomerKey','Last order','Recency days','Distinct orders','Revenue USD','Profit USD','R score','F score','M score','Segment'],rfm[:100],[18,18,18,18,20,20,12,12,12,30]);
for c in 'EF':fmt(rr,c,100,'$#,##0.00')
cc=sheet('Cohort Retention','Monthly cohort retention | incomplete months blank',['First order month','Cohort size']+[f'M{i}' for i in range(13)],cohort,[22,16]+[10]*13);cc.get_range(f'C4:O{len(cohort)+3}').set_number_format('0.0%');cc.get_range(f'C4:O{len(cohort)+3}').conditional_formats.add_color_scale({'minColor':'#FFFFFF','midColor':'#B7E3E5','maxColor':'#087F8C'})
pp=sheet('Product Pareto','Product concentration | sorted by gross profit',['ProductKey','Product','Category','Revenue USD','COGS USD','Gross profit USD','Cumulative share'],pareto,[15,48,30,20,20,20,20]);formula(pp,'F',len(pareto),lambda i:f'=D{i}-E{i}');formula(pp,'G',len(pareto),lambda i:f'=F{i}/Overview!$B$12' if i==4 else f'=G{i-1}+F{i}/Overview!$B$12');pp.get_range(f'D4:F{len(pareto)+3}').set_number_format('$#,##0.00');fmt(pp,'G',len(pareto),'0.0%')
st=sheet('Store Productivity','Physical stores | full-year 2019, open at start',['StoreKey','Country','State','Square metres','Revenue USD','COGS USD','Distinct orders','Revenue per sqm','Profit per sqm'],[r+[None,None] for r in store_rows],[14,20,31,18,20,20,18,21,21]);n=len(store_rows);formula(st,'H',n,lambda i:f'=E{i}/D{i}');formula(st,'I',n,lambda i:f'=(E{i}-F{i})/D{i}');st.get_range(f'H4:I{n+3}').set_number_format('$#,##0.00');st.get_range(f'E4:F{n+3}').set_number_format('$#,##0.00')
ca=sheet('Category Profit','Category profitability | all observed orders',['Category','Revenue USD','COGS USD','Units','Gross profit USD','Gross margin','Profit per unit'],[[k,*v,None,None,None] for k,v in sorted(cat.items())],[32,20,20,16,20,18,20]);n=len(cat);formula(ca,'E',n,lambda i:f'=B{i}-C{i}');formula(ca,'F',n,lambda i:f'=E{i}/B{i}');formula(ca,'G',n,lambda i:f'=E{i}/D{i}');
for c in 'BCEG':fmt(ca,c,n,'$#,##0.00')
fmt(ca,'F',n,'0.0%')
checks=[['Revenue vs customer aggregation',sum(float(r['EstimatedRevenueUSD']) for r in sales),sum(a[2] for a in customers.values())],['Profit vs product aggregation',sum(float(r['EstimatedGrossProfitUSD']) for r in sales),total],['Segment customer count',len(customers),sum(a[0] for a in seg.values())],['Cohort customer count',len(customers),sum(len(ids) for ids in coh.values())]]
assert all(abs(a-b)<.01 for _,a,b in checks)
qa=sheet('Validation','Independent reconciliation',['Check','Source','Calculated','Difference','Status'],[r+[None,None] for r in checks],[42,22,22,18,16]);formula(qa,'D',4,lambda i:f'=B{i}-C{i}');formula(qa,'E',4,lambda i:f'=IF(ABS(D{i})<0.01,"PASS","FAIL")');fmt(qa,'D',4,'0.0000')
print(wb.inspect({'kind':'table','range':'Validation!A3:E7','include':'values,formulas','table_max_rows':5,'table_max_cols':5}).ndjson)
SpreadsheetFile.export_xlsx(wb).save(str(ROOT/'Retail_Advanced_Analysis.xlsx'))
metrics={'cutoff':cut,'active_customers':len(customers),'repeat_customers':sum(len(a[0])>=2 for a in customers.values()),'threshold_products':threshold,'sold_products':len(prod),'recency_thresholds':rt,'monetary_thresholds':mt,'segments':dict(seg),'eligible_stores':len(store_rows),'checks':checks}
(ROOT/'metrics.json').write_text(json.dumps(metrics,indent=2))
for name,headers,rows in [('CustomerRFM',['CustomerKey','LastOrder','RecencyDays','DistinctOrders','RevenueUSD','ProfitUSD','RScore','FScore','MScore','Segment'],rfm),('CohortRetention',['Cohort','Size']+[f'M{i}' for i in range(13)],cohort)]:
 with open(ROOT/(name+'.csv'),'w',newline='') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
print(metrics)
