import csv, json, io, zipfile, collections as C, datetime as dt, decimal as D, pathlib, sys, hashlib, xml.etree.ElementTree as ET
P=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parent.parent
O=pathlib.Path(__file__).resolve().parent
Z={i:zipfile.ZipFile(P/f'Retail_Phase_{i}.zip') for i in range(2,9)}
def raw(n):return list(csv.DictReader((P/n).open(encoding='cp1252',newline='')))
def rows(i,n):return list(csv.DictReader(io.StringIO(Z[i].read(n).decode('utf-8-sig'))))
def js(i,n):return json.loads(Z[i].read(n))
def cents(v):return int((D.Decimal(str(v).replace('$','').replace(',','').strip())*100).quantize(D.Decimal('1')))
def date(v):return dt.datetime.strptime(v,'%m/%d/%Y').date().isoformat() if v else ''
checks=[]
def check(n,actual,expected,scope='Data'):
 checks.append([scope,n,'PASS' if actual==expected else 'FAIL',str(expected),str(actual)])
def pending(n,detail):checks.append(['Desktop',n,'PENDING','Native application verification',detail])
s=raw('Sales.csv'); p={r['ProductKey']:r for r in raw('Products.csv')}; c={r['CustomerKey'] for r in raw('Customers.csv')}; st={r['StoreKey'] for r in raw('Stores.csv')}; ex={(date(r['Date']),r['Currency']):D.Decimal(r['Exchange']) for r in raw('Exchange_Rates.csv')}
f=rows(2,'data/processed/FactSales.csv'); index={(r['OrderNumber'],r['LineItem']):r for r in f}; check('Unique source order lines',len({(r['Order Number'],r['Line Item']) for r in s}),len(s));check('Unique processed order lines',len(index),len(s)); mism=C.Counter(); monthly=C.defaultdict(lambda:[0,0,0]); customer=C.defaultdict(lambda:[0,0,set(),[]]); annual=C.defaultdict(lambda:[0,0,0]); total=[0,0,0]; orders=set(); cohort=C.defaultdict(set); customer_months=C.defaultdict(set)
for r in s:
 k=(r['Order Number'],r['Line Item']); q=int(r['Quantity']); prod=p[r['ProductKey']]; rev=q*cents(prod['Unit Price USD']); cost=q*cents(prod['Unit Cost USD']); od=date(r['Order Date']); dd=date(r['Delivery Date']); rate=ex[(od,r['Currency Code'])]; a=index.get(k,{})
 expected={'OrderDate':od,'DeliveryDate':dd,'CustomerKey':r['CustomerKey'],'StoreKey':r['StoreKey'],'ProductKey':r['ProductKey'],'Quantity':str(q),'CurrencyCode':r['Currency Code']}
 for field,v in expected.items():
  if a.get(field)!=v:mism[field]+=1
 for field,v in [('EstimatedRevenueUSD',rev),('EstimatedCOGSUSD',cost),('EstimatedGrossProfitUSD',rev-cost)]:
  if not a or cents(a[field])!=v:mism[field]+=1
 if a and D.Decimal(a['Exchange'])!=rate:mism['Exchange']+=1
 if a and abs(D.Decimal(a['EstimatedRevenueLocal'])-D.Decimal(rev)/100*rate)>D.Decimal('0.000001'):mism['Local conversion']+=1
 days=(dt.date.fromisoformat(dd)-dt.date.fromisoformat(od)).days if dd else None
 if a and (int(float(a['DeliveryDays'])) if a['DeliveryDays'] else None)!=days:mism['DeliveryDays']+=1
 for field,valid in [('Customer FK',r['CustomerKey'] in c),('Store FK',r['StoreKey'] in st),('Quantity positive',q>0)]:
  if not valid:mism[field]+=1
 for v in (total,monthly[od[:7]],annual[od[:4]]):v[0]+=rev;v[1]+=cost;v[2]+=q
 cu=customer[r['CustomerKey']];cu[0]+=rev;cu[1]+=cost;cu[2].add(k[0]);cu[3].append(od);orders.add(k[0]);customer_months[r['CustomerKey']].add(od[:7])
check('Source-to-fact field discrepancies',dict(mism),{});check('Fact row count',len(f),len(s))
for i in (3,7,8):check(f'Phase {i} fact identical to Phase 2',hashlib.sha256(Z[i].read('data/FactSales.csv')).hexdigest(),hashlib.sha256(Z[2].read('data/processed/FactSales.csv')).hexdigest(),'Cross-phase')
control={'revenue':total[0],'cost':total[1],'profit':total[0]-total[1],'units':total[2],'orders':len(orders),'customers':len(customer),'rows':len(s)}
for key,v in js(8,'documentation/Validation.json').items():
 if key in control:check('Phase 8 '+key,cents(v) if key in ('revenue','cost','profit') else v,control[key],'Cross-phase')
for r in js(4,'metrics.json')['annual']:check('Phase 4 annual '+r[0],[cents(r[1]),cents(r[2]),r[4]],annual[r[0]],'Cross-phase')
rf=rows(5,'CustomerRFM.csv'); bad=0
for r in rf:
 a=customer[r['CustomerKey']];bad+=int([cents(r['RevenueUSD']),cents(r['ProfitUSD']),int(r['DistinctOrders']),r['LastOrder']]!=[a[0],a[0]-a[1],len(a[2]),max(a[3])])
check('RFM unique customer coverage',len({r['CustomerKey'] for r in rf}),len(customer));check('RFM financial/order/date discrepancies',bad,0)
for k,a in customer.items():cohort[min(a[3])[:7]].add(k)
cr=rows(5,'CohortRetention.csv');bad=0; cutoff='2021-01'
for r in cr:
 members=cohort[r['Cohort']];bad+=int(int(r['Size'])!=len(members)); y,m=map(int,r['Cohort'].split('-'))
 for j in range(13):
  month=f'{y+(m-1+j)//12:04d}-{(m-1+j)%12+1:02d}'; val=r[f'M{j}']; exp=sum(month in customer_months[k] for k in members)/len(members)
  if month<=cutoff:bad+=int(not val or abs(float(val)-exp)>1e-9)
  else:bad+=int(bool(val))
check('Cohort cell discrepancies (partial last month excluded)',bad,0)
h=rows(6,'MonthlyHistory.csv');check('Complete forecast months',len(h),61);check('Monthly history discrepancies',sum([cents(r['EstimatedRevenueUSD']),cents(r['EstimatedCOGSUSD']),int(r['Units'])]!=monthly[r['Month']] for r in h),0)
months=sorted(k for k in monthly if k<'2021-02');v=[monthly[k][0] for k in months];scores={k:sum(abs(v[i]-fn(i)) for i in range(48,61))/sum(v[48:]) for k,fn in [('Naive',lambda i:v[i-1]),('Seasonal naive',lambda i:v[i-12]),('Trailing 3 mean',lambda i:sum(v[i-3:i])/3)]};reported=js(6,'metrics.json');check('Forecast WAPE discrepancies',sum(abs(scores[k]-reported['wape'][k])>1e-10 for k in scores),0);check('Forecast selected model',reported['selected'],min(scores,key=scores.get))
# Recompute each dashboard cube row directly from source fact and dimensions.
prod={r['ProductKey']:r for r in rows(7,'data/DimProduct.csv')};cust={r['CustomerKey']:r for r in rows(7,'data/DimCustomer.csv')};stores={r['StoreKey']:r for r in rows(7,'data/DimStore.csv')};cube=rows(7,'data/DashboardCube.csv'); ag=C.defaultdict(lambda:[0,0,0,set(),set(),0]);
for r in f:
 for year in (r['OrderDate'][:4],'All'):
  for ch in (stores[r['StoreKey']]['Channel'],'All'):
   for b,m in [('KPI','Total'),('Month',str(int(r['OrderDate'][5:7]))),('Category',prod[r['ProductKey']]['Category']),('Market',cust[r['CustomerKey']]['Country'])]:
    a=ag[(year,ch,b,m)];a[0]+=cents(r['EstimatedRevenueUSD']);a[1]+=cents(r['EstimatedCOGSUSD']);a[2]+=int(r['Quantity']);a[3].add(r['OrderNumber']);a[4].add(r['CustomerKey']);a[5]+=1
bad=0
for r in cube:
 a=ag[(r['Year'],r['Channel'],r['Breakdown'],r['Member'])];bad+=int([cents(r['Revenue USD']),cents(r['COGS USD']),cents(r['Profit USD']),int(r['Units']),int(r['Orders']),int(r['Customers']),int(r['Lines'])]!=[a[0],a[1],a[0]-a[1],a[2],len(a[3]),len(a[4]),a[5]])
check('Dashboard cube row discrepancies (all breakdowns)',bad,0)
check('Dashboard cube unique keys',len({(r['Year'],r['Channel'],r['Breakdown'],r['Member']) for r in cube}),len(cube))
for i,z in Z.items():
 check(f'Phase {i} ZIP integrity',z.testzip(),None,'Files')
 for name in z.namelist():
  if not name.endswith('.xlsx'):continue
  x=zipfile.ZipFile(io.BytesIO(z.read(name))); errors=[]; formulas=0; missing=0
  for sn in x.namelist():
   if not sn.startswith('xl/worksheets/sheet') or not sn.endswith('.xml'):continue
   root=ET.fromstring(x.read(sn)); ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
   for cell in root.findall('.//m:c',ns):
    if cell.get('t')=='e':errors.append(f'{sn}:{cell.get("r")}')
    if cell.find('m:f',ns) is not None:
     formulas+=1; vv=cell.find('m:v',ns);missing+=int(vv is None or vv.text is None)
  check(f'Phase {i} cached Excel error cells',len(errors),0,'Workbook');checks.append(['Workbook',f'Phase {i} formula cache coverage','INFO',str(formulas),f'{missing} missing cached values'])
model=js(8,'power-bi/Retail.SemanticModel/model.bim')['model']; tables={t['name']:{'columns':{c['name'] for c in t.get('columns',[])},'measures':{m['name'] for m in t.get('measures',[])}} for t in model['tables']};bad=0
for r in model['relationships']:
 for side in ('from','to'):bad+=int(r[side+'Column'] not in tables.get(r[side+'Table'],{}).get('columns',set()))
check('Power BI relationship endpoint discrepancies',bad,0,'Power BI');check('Power BI relationships',len(model['relationships']),4,'Power BI');check('Power BI measures',sum(len(t['measures']) for t in tables.values()),30,'Power BI')
visuals=[n for n in Z[8].namelist() if n.endswith('/visual.json')];check('Power BI visuals',len(visuals),38,'Power BI');check('Power BI pages',sum(n.endswith('/page.json') for n in Z[8].namelist()),5,'Power BI');bad=[]
def walk(x):
 if isinstance(x,dict):
  for kind in ('Column','Measure'):
   if kind in x and isinstance(x[kind],dict):
    q=x[kind];entity=q.get('Expression',{}).get('SourceRef',{}).get('Entity');prop=q.get('Property');
    if entity and prop and prop not in tables.get(entity,{}).get(kind.lower()+'s',set()):bad.append((entity,prop))
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
for n in visuals:walk(js(8,n))
check('Power BI visual field reference discrepancies',bad,[],'Power BI')
for n,d in [('Excel recalculation and chart rendering','Open all workbooks; force recalculation; test filters and scenario inputs'),('Power BI open, refresh and DAX execution','Configure paths, open PBIP, refresh, compare cards and filter results'),('Cross-platform live integration','Shared CSVs only; verify refreshable connections manually'),('Public data redistribution permission','Verify source licence before publishing')]:pending(n,d)
with (O/'QA_Results.csv').open('w',newline='') as out:w=csv.writer(out);w.writerow(['Scope','Check','Status','Expected','Actual']);w.writerows(checks)
summary=C.Counter(r[2] for r in checks);(O/'Validation.json').write_text(json.dumps({'status_counts':dict(summary),'controls_cents_and_counts':control,'forecast_wape':scores},indent=2));print(summary);print([r for r in checks if r[2]=='FAIL'])
