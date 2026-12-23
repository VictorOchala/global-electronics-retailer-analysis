import csv, collections, pathlib, statistics, math
from artifact_tool import Workbook, SpreadsheetFile
p=pathlib.Path(__file__).resolve().parent
def read(n):
 with (p/'data'/f'{n}.csv').open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
f=read('FactSales'); dims={n:read(n) for n in ['DimCustomer','DimProduct','DimStore','DimDate']}; checks=[]
for n,k,fk in [('DimCustomer','CustomerKey','CustomerKey'),('DimProduct','ProductKey','ProductKey'),('DimStore','StoreKey','StoreKey'),('DimDate','Date','OrderDate')]:
 keys=[r[k] for r in dims[n]]; ks=set(keys); checks.extend([[n+' duplicate keys',len(keys)-len(ks),0],[n+' orphan sales lines',sum(r[fk] not in ks for r in f),0]])
checks.append(['Duplicate order lines',len(f)-len({(r['OrderNumber'],r['LineItem']) for r in f}),0]); checks.append(['Inconsistent order customer',sum(len(v)>1 for v in (lambda d:d)(collections.defaultdict(set)).values()),0])
orders=collections.defaultdict(set)
for r in f:orders[r['OrderNumber']].add(r['CustomerKey'])
checks[-1][1]=sum(len(v)>1 for v in orders.values())
def metrics(rows):
 rev=math.fsum(float(r['EstimatedRevenueUSD']) for r in rows); cost=math.fsum(float(r['EstimatedCOGSUSD']) for r in rows); delivery=[int(r['DeliveryDays']) for r in rows if r['DeliveryDays']]; return [rev,cost,math.fsum(float(r['EstimatedGrossProfitUSD']) for r in rows),len({r['OrderNumber'] for r in rows}),sum(int(r['Quantity']) for r in rows),len(rows),len({r['CustomerKey'] for r in rows}),len(delivery),sum(delivery)]
headers=['Period','Revenue USD','COGS USD','Gross profit USD','Orders','Units','Sales lines','Active customers','Delivered lines','Delivery days sum','Gross margin','AOV USD','Avg delivery days']
wb=Workbook.create(); head=wb.worksheets.add('Read me'); head.get_range('A1:B7').values=[['GLOBAL ELECTRONICS | PHASE 3','KPI validation workbook'],['Purpose','Independent control totals for Excel and Power BI data models'],['Source','Phase 2 processed CSV files supplied in this package'],['Coverage',min(r['OrderDate'] for r in f)+' to '+max(r['OrderDate'] for r in f)],['Important','Distinct orders and customers are not additive across groups.'],['Model status','Native Power Pivot and Power BI relationships require desktop setup.'],['Guide','documentation/Replication_Guide.md']]; head.get_range('A:A').format.column_width=32; head.get_range('B:B').format.column_width=95
style={'fill':'#17365D','font':{'bold':True,'color':'#FFFFFF'},'row_height':30,'wrap_text':True}; head.get_range('A1:B1').format=style

def sheet(name,groups):
 s=wb.worksheets.add(name); data=[[k]+metrics(v) for k,v in groups]; n=len(data)+1; s.get_range_by_indexes(0,0,n,10).values=[headers[:10]]+data;s.get_range('K1:M1').values=[headers[10:]]; s.get_range(f'K2:M{n}').formulas=[[f'=IF(B{i}=0,"",D{i}/B{i})',f'=IF(E{i}=0,"",B{i}/E{i})',f'=IF(I{i}=0,"",J{i}/I{i})'] for i in range(2,n+1)];s.get_range('A1:M1').format=style;s.get_range('A:A').format.column_width=26;s.get_range('B:M').format.column_width=17;s.get_range(f'B2:D{n}').set_number_format('$#,##0.00');s.get_range(f'E2:J{n}').set_number_format('#,##0');s.get_range(f'K2:K{n}').set_number_format('0.00%');s.get_range(f'L2:L{n}').set_number_format('$#,##0.00');s.get_range(f'M2:M{n}').set_number_format('0.00');s.freeze_panes.freeze_rows(1);return s
sheet('Overall',[('All observed dates',f)])
for name,fn in [('Monthly',lambda r:r['OrderDate'][:7]),('Annual',lambda r:r['OrderDate'][:4]),('Category',lambda r:product[r['ProductKey']]['Category']),('Channel',lambda r:store[r['StoreKey']]['Channel']),('Customer country',lambda r:customer[r['CustomerKey']]['Country'])]:
 product={r['ProductKey']:r for r in dims['DimProduct']};store={r['StoreKey']:r for r in dims['DimStore']};customer={r['CustomerKey']:r for r in dims['DimCustomer']};g=collections.defaultdict(list)
 for r in f:g[fn(r)].append(r)
 sheet(name,sorted(g.items()))
s=wb.worksheets.add('Quality checks');s.get_range_by_indexes(0,0,len(checks)+1,3).values=[['Check','Actual','Expected']]+checks;s.get_range('D1').values=[['Status']];s.get_range(f'D2:D{len(checks)+1}').formulas=[[f'=IF(B{i}=C{i},"PASS","FAIL")'] for i in range(2,len(checks)+2)];s.get_range('A1:D1').format=style;s.get_range('A:A').format.column_width=38;s.get_range('B:D').format.column_width=18
print(wb.inspect({'kind':'table','range':'Overall!A1:M2','include':'values,formulas','table_max_cols':13}).ndjson,flush=True)
print(wb.inspect({'kind':'match','search_term':'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A','options':{'use_regex':True,'max_results':20}}).ndjson,flush=True)
wb.render({'sheet_name':'Overall','range':'A1:M3','scale':1}).save(str(p/'preview.png'))
SpreadsheetFile.export_xlsx(wb).save(str(p/'KPI_Validation.xlsx'))
with (p/'documentation'/'control_totals.csv').open('w',newline='') as o:csv.writer(o).writerows([headers[:10],['All observed dates']+metrics(f)])
print(metrics(f),checks,flush=True)
