"""Recreate the 11 CSV inputs locally; does not overwrite the tested PBIP. Python 3 standard library only."""
from pathlib import Path
import argparse, subprocess, sys, tempfile, shutil
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('raw_folder',type=Path)
parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'data')
args=parser.parse_args()
output=args.output.resolve(); output.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable,str(Path(__file__).resolve().parent.parent/'phase2'/'prepare_data.py'),str(args.raw_folder.resolve()),tmp],check=True)
    for name in ('FactSales','DimCustomer','DimProduct','DimStore','DimDate'):
        shutil.copyfile(Path(tmp)/'data'/'processed'/f'{name}.csv',output/f'{name}.csv')

import csv, collections as C, datetime as dt, pathlib, math, json
DATA=output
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

def save(name,header,rows):
    with (output/(name+'.csv')).open('w',newline='',encoding='utf-8') as fh:
        writer=csv.writer(fh); writer.writerow(header); writer.writerows(rows)
save('CustomerRFM',['CustomerKey','LastOrder','RecencyDays','DistinctOrders','RevenueUSD','ProfitUSD','RScore','FScore','MScore','Segment'],rfm)
save('CohortLong',['Cohort','MonthOffset','CohortSize','RetainedCustomers'],[[m,i,size,round(rate*size)] for m,size,*rates in cohort for i,rate in enumerate(rates) if rate is not None])
monthly=C.defaultdict(lambda:[0.,0.,0])
for r in sales:
    a=monthly[r['OrderDate'][:7]]; a[0]+=float(r['EstimatedRevenueUSD']); a[1]+=float(r['EstimatedCOGSUSD']); a[2]+=int(r['Quantity'])
save('MonthlyHistory',['Month','EstimatedRevenueUSD','EstimatedCOGSUSD','Units'],[[m,*monthly[m]] for m in sorted(monthly) if m<cut[:7]])
for name in ('PriceChange','VolumeChange','CostChange'):
    save(name,['Change'],[[i/100] for i in range(-20,21,5)])
print('Prepared 11 local CSV tables in',output)
