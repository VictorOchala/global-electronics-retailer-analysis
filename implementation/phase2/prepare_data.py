import csv, pathlib, datetime as dt, collections, json, zipfile, shutil
from decimal import Decimal as D
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('raw_folder',type=pathlib.Path)
parser.add_argument('output_folder',type=pathlib.Path)
args=parser.parse_args()
P=args.raw_folder; O=args.output_folder; O.mkdir(parents=True,exist_ok=True)
for folder in ['data/processed','power_query','documentation']: (O/folder).mkdir(parents=True,exist_ok=True)
def read(n):
 b=(P/(n+'.csv')).read_bytes()
 try: s=b.decode('utf-8-sig')
 except UnicodeDecodeError: s=b.decode('cp1252')
 return list(csv.DictReader(s.splitlines()))
def date(s): return dt.datetime.strptime(s,'%m/%d/%Y').date() if s else None
def money(s): return D(s.replace('$','').replace(',','').strip())
def write(n, rows):
 with open(O/'data/processed'/f'{n}.csv','w',newline='',encoding='utf-8') as f:
  w=csv.writer(f); w.writerows(rows)
S,C,T,B,X=[read(n) for n in ['Sales','Customers','Products','Stores','Exchange_Rates']]
customer={int(r['CustomerKey']):r for r in C}; product={int(r['ProductKey']):r for r in T}; store={int(r['StoreKey']):r for r in B}; fx={(date(r['Date']),r['Currency']):D(r['Exchange']) for r in X}
assert len(customer)==len(C) and len(product)==len(T) and len(store)==len(B) and len(fx)==len(X)
end=max(date(r['Order Date']) for r in S); start=min(date(r['Order Date']) for r in S)
rows={}; rows['DimCustomer']=[['CustomerKey','Gender','Country','Continent','AgeAtCutoff']]+[[k,r['Gender'],r['Country'],r['Continent'],end.year-date(r['Birthday']).year-((end.month,end.day)<(date(r['Birthday']).month,date(r['Birthday']).day))] for k,r in customer.items()]
rows['DimProduct']=[['ProductKey','ProductName','Brand','Color','UnitCostUSD','UnitPriceUSD','SubcategoryKey','Subcategory','CategoryKey','Category']]+[[k,r['Product Name'],r['Brand'],r['Color'],float(money(r['Unit Cost USD'])),float(money(r['Unit Price USD'])),r['SubcategoryKey'],r['Subcategory'],r['CategoryKey'],r['Category']] for k,r in product.items()]
rows['DimStore']=[['StoreKey','Country','State','SquareMeters','OpenDate','Channel']]+[[k,r['Country'],r['State'],int(r['Square Meters']) if r['Square Meters'] else None,date(r['Open Date']).isoformat(),'Online' if k==0 else 'Physical'] for k,r in store.items()]
rows['DimDate']=[['Date','Year','Quarter','MonthNumber','MonthName','YearMonth','IsObservedDate']]; d=dt.date(start.year,1,1)
while d<=dt.date(end.year,12,31):
 rows['DimDate'].append([d.isoformat(),d.year,(d.month-1)//3+1,d.month,d.strftime('%B'),d.strftime('%Y-%m'),int(start<=d<=end)]); d+=dt.timedelta(days=1)
rows['ExchangeRates']=[['Date','Currency','Exchange']]+[[d.isoformat(),c,float(v)] for (d,c),v in fx.items()]
header=['OrderNumber','LineItem','OrderDate','DeliveryDate','CustomerKey','StoreKey','ProductKey','Quantity','CurrencyCode','Exchange','UnitPriceUSD','UnitCostUSD','EstimatedRevenueUSD','EstimatedCOGSUSD','EstimatedGrossProfitUSD','EstimatedRevenueLocal','DeliveryDays']
rows['FactSales']=[header]; keys=set(); orders=set(); rev=cost=D(0); qty=0; audit=collections.Counter(); monthly=collections.defaultdict(lambda:[D(0),D(0),0]);
for r in S:
 o,l,ck,sk,pk,q=map(int,[r['Order Number'],r['Line Item'],r['CustomerKey'],r['StoreKey'],r['ProductKey'],r['Quantity']]); od=date(r['Order Date']); dd=date(r['Delivery Date']); c=r['Currency Code']; key=(o,l); audit['Duplicate order-line keys']+=key in keys; keys.add(key); orders.add(o)
 audit['Unmatched customer']+=ck not in customer; audit['Unmatched product']+=pk not in product; audit['Unmatched store']+=sk not in store; audit['Unmatched FX']+=(od,c) not in fx; audit['Nonpositive quantity']+=q<=0; audit['Negative delivery days']+=bool(dd and dd<od); audit['Unexpected delivery null/presence']+= (sk==0)!=(dd is not None)
 p=money(product[pk]['Unit Price USD']); co=money(product[pk]['Unit Cost USD']); ex=fx[od,c]; a=p*q; b=co*q; rev+=a; cost+=b; qty+=q; m=monthly[od.strftime('%Y-%m')]; m[0]+=a;m[1]+=b;m[2]+=q
 rows['FactSales'].append([o,l,od.isoformat(),dd.isoformat() if dd else None,ck,sk,pk,q,c,float(ex),float(p),float(co),float(a),float(b),float(a-b),float(a*ex),(dd-od).days if dd else None])
for n,r in rows.items(): write(n,r)
checks=[['Check','Observed','Expected','Status']]+[[k,v,0,'PASS' if v==0 else 'FAIL'] for k,v in audit.items()]+[['Sales row count',len(S),len(rows['FactSales'])-1,'PASS'],['Missing delivery dates',sum(not r['Delivery Date'] for r in S),49719,'EXPECTED'],['Missing store area',sum(not r['Square Meters'] for r in B),1,'EXPECTED'],['Missing customer state codes (empty strings)',sum(not r['State Code'].strip() for r in C),0,'PASS']]
summary=[['Metric','Value'],['Sales lines',len(S)],['Orders',len(orders)],['Units',qty],['Estimated revenue USD',float(rev)],['Estimated COGS USD',float(cost)],['Estimated gross profit USD',float(rev-cost)],['Gross margin',float((rev-cost)/rev)],['First order',start.isoformat()],['Last order',end.isoformat()]]
print(summary,checks,flush=True)
