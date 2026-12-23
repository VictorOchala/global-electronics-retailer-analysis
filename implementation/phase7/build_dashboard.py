from pathlib import Path
import csv, collections, itertools, json
from artifact_tool import Workbook, SpreadsheetFile
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
 with open(p,'w',newline='',encoding='utf-8') as f:csv.writer(f).writerows(rows)
products={r['ProductKey']:r for r in read(DATA/'DimProduct.csv')}; stores={r['StoreKey']:r for r in read(DATA/'DimStore.csv')}; customers={r['CustomerKey']:r for r in read(DATA/'DimCustomer.csv')}
facts=read(DATA/'FactSales.csv'); cats=sorted({r['Category'] for r in products.values()}); countries=sorted({r['Country'] for r in customers.values()}); years=list(range(2016,2022)); channels=['All','Online','Physical']
# Aggregate from complete transaction history, preserving distinct order/customer counts.
class Agg:
 def __init__(self):self.rev=self.cost=self.units=self.lines=0;self.orders=set();self.customers=set()
 def add(self,r):
  self.rev+=round(float(r['EstimatedRevenueUSD'])*100);self.cost+=round(float(r['EstimatedCOGSUSD'])*100);self.units+=int(r['Quantity']);self.lines+=1;self.orders.add(r['OrderNumber']);self.customers.add(r['CustomerKey'])
 def values(self):return [self.rev/100,self.cost/100,(self.rev-self.cost)/100,self.units,len(self.orders),len(self.customers),self.lines]
agg=collections.defaultdict(Agg); total=Agg()
for r in facts:
 y=int(r['OrderDate'][:4]); m=int(r['OrderDate'][5:7]); ch=stores[r['StoreKey']]['Channel']; cat=products[r['ProductKey']]['Category']; country=customers[r['CustomerKey']]['Country']; total.add(r)
 for c in ['All',ch]:
  for kind,key in [('KPI','Total'),('Month',m),('Category',cat),('Market',country)]:agg[y,c,kind,key].add(r)
rows=[['Year','Channel','Breakdown','Member','Revenue USD','COGS USD','Profit USD','Units','Orders','Customers','Lines']]
for y,c in itertools.product(years,channels):
 for kind,keys in [('KPI',['Total']),('Month',range(1,13)),('Category',cats),('Market',countries)]:
  for k in keys:rows.append([y,c,kind,str(k),*agg[y,c,kind,k].values()])
write(DATA/'DashboardCube.csv',rows)
wb=Workbook.create(); d=wb.worksheets.add('Executive'); cust=wb.worksheets.add('Customer'); sc=wb.worksheets.add('Scenario'); fc=wb.worksheets.add('Forecast'); qa=wb.worksheets.add('Checks'); cube=wb.worksheets.add('DashboardCube'); src=wb.worksheets.add('Sources')
navy='#142D43'; teal='#087E83'; pale='#E8F3F3'; ink='#20384C'; grey='#EDF2F6'; money='"$"#,##0;[Red]("$"#,##0);"$"0'; pct='0.0%'; num='#,##0'
def val(s,a,v):s.get_range(a).values=[[v]]
def form(s,a,f):s.get_range(a).formulas=[[f]]
def band(s,a,t):
 s.merge_cells(a); r=s.get_range(a);r.format={'fill':navy,'font':{'bold':True,'color':'#FFFFFF','size':15},'row_height':30};val(s,a.split(':')[0],t)
def note(s,a,t):
 s.merge_cells(a);r=s.get_range(a);r.format={'fill':grey,'font':{'color':ink,'size':10},'row_height':23};val(s,a.split(':')[0],t)
def head(s,a):s.get_range(a).format={'fill':teal,'font':{'bold':True,'color':'#FFFFFF'},'row_height':22,'wrap_text':True}
def base(s):s.get_range('A:P').format.column_width=12;s.get_range('A1:P45').format.font.name='Calibri'
for s in [d,cust,sc,fc,qa,src]:base(s)
cube.get_range_by_indexes(0,0,len(rows),11).values=rows;head(cube,'A1:K1');cube.get_range('A:K').format.column_width=17;cube.get_range('D:D').format.column_width=34;cube.freeze_panes.freeze_rows(1);cube.get_range(f'E2:G{len(rows)}').set_number_format(money)
end=len(rows)
def sumf(col,kind,member):return f'=SUMIFS(DashboardCube!${col}$2:${col}${end},DashboardCube!$A$2:$A${end},$B$4,DashboardCube!$B$2:$B${end},$F$4,DashboardCube!$C$2:$C${end},"{kind}",DashboardCube!$D$2:$D${end},{member})'
band(d,'A1:P1','GLOBAL ELECTRONICS | Executive intelligence');note(d,'A2:P2','Estimated USD financials | Select a year and sales channel | February 2021 is incomplete')
val(d,'A4','Year');val(d,'B4',2019);val(d,'E4','Channel');val(d,'F4','All');d.get_range('F:F').format.column_width=15
for a,vs in [('B4',[str(y) for y in years]),('F4',channels)]:d.get_range(a).data_validation={'rule':{'type':'list','values':vs}};d.get_range(a).format={'fill':'#FFF2C6','font':{'bold':True,'color':'#075B91'}}
for a,b,label,f,fmt in [('A6:D6','A7:D8','Estimated revenue',sumf('E','KPI','"Total"'),money),('E6:H6','E7:H8','Estimated gross profit',sumf('G','KPI','"Total"'),money),('I6:L6','I7:L8','Gross margin','=IFERROR(E7/A7,0)',pct),('M6:P6','M7:P8','Distinct orders',sumf('I','KPI','"Total"'),num),('A10:D10','A11:D12','Units sold',sumf('H','KPI','"Total"'),num),('E10:H10','E11:H12','Active customers',sumf('J','KPI','"Total"'),num),('I10:L10','I11:L12','Average order value','=IFERROR(A7/M7,0)',money),('M10:P10','M11:P12','Estimated COGS',sumf('F','KPI','"Total"'),money)]:
 d.merge_cells(a);head(d,a);val(d,a.split(':')[0],label);d.merge_cells(b);d.get_range(b).format={'fill':pale,'font':{'bold':True,'size':19,'color':ink},'row_height':23};form(d,b.split(':')[0],f);d.get_range(b).set_number_format(fmt)
note(d,'A14:P14','2021: January complete, February partial, March to December unobserved. Do not compare full-year totals directly.')
# chart helpers, placed below the dashboard and visible for auditing
for a,headers,keys,kind,cols in [('A48',['Month','Revenue','Profit'],list(range(1,13)),'Month',['E','G']),('E48',['Category','Revenue','Profit'],cats,'Category',['E','G']),('I48',['Customer market','Revenue'],countries,'Market',['E'])]:
 start=ord(a[0])-65;d.get_range_by_indexes(47,start,1,len(headers)).values=[headers]
 for i,k in enumerate(keys,49):
  val(d,f'{a[0]}{i}',str(k))
  for j,col in enumerate(cols,1):
   target=chr(65+start+j)+str(i);f=sumf(col,kind,f'${a[0]}{i}');
   if kind=='Month':f=f'=IF(AND($B$4=2021,VALUE(${a[0]}{i})>2),NA(),'+f[1:]+')'
   form(d,target,f)
 d.get_range_by_indexes(48,start+1,len(keys),len(cols)).set_number_format(money)
def chart(s,typ,r,title,a,b):
 c=s.charts.add(typ,s.get_range(r));c.title_text=title;c.has_legend=True if typ=='line' else False;c.set_position(a,b);return c
chart(d,'line','A48:C60','Monthly estimated revenue and profit','A16','I31')
chart(d,'bar',f'E48:F{48+len(cats)}','Revenue by product category','I16','Q31')
chart(d,'bar',f'I48:J{48+len(countries)}','Revenue by customer market','A32','I46')
chart(d,'bar',f'E48:E{48+len(cats)}','', 'I32','Q46').delete() if False else None
# separate category profit chart with explicit data series
c=d.charts.add('bar',{'title':'Gross profit by category','has_legend':False});ser=c.series.add('Estimated gross profit');ser.category_formula=f"'Executive'!$E$49:$E${48+len(cats)}";ser.formula=f"'Executive'!$G$49:$G${48+len(cats)}";c.set_position('I32','Q46')
# Customer all-history dashboard
band(cust,'A1:P1','CUSTOMER INTELLIGENCE | Full observed history');note(cust,'A2:P2','RFM snapshot at 20 February 2021 | Independent of Executive filters')
rfm=read(DATA/'CustomerRFM.csv'); seg=collections.defaultdict(lambda:[0,0,0]);
for r in rfm:
 x=seg[r['Segment']];x[0]+=1;x[1]+=float(r['RevenueUSD']);x[2]+=float(r['ProfitUSD'])
cr=[['Segment','Customers','Revenue USD','Profit USD']]+[[k,*v] for k,v in sorted(seg.items())];cust.get_range_by_indexes(4,0,len(cr),4).values=cr;head(cust,'A5:D5');cust.get_range('A:A').format.column_width=26;cust.get_range('B:D').format.column_width=18;cust.get_range(f'C6:D{5+len(seg)}').set_number_format(money);chart(cust,'bar',f'A5:B{5+len(seg)}','Customers by RFM segment','F5','P20')
co=read(DATA/'CohortRetention.csv');headers=list(co[0]);cust.get_range_by_indexes(22,0,1,len(headers)).values=[headers];head(cust,'A23:O23');matrix=[[r['Cohort'],int(r['Size'])]+[float(r[h]) if r[h] else None for h in headers[2:]] for r in co];cust.get_range_by_indexes(23,0,len(matrix),len(headers)).values=matrix;cust.get_range(f'C24:O{23+len(matrix)}').set_number_format(pct);cust.get_range(f'D24:O{23+len(matrix)}').conditional_formats.add_color_scale({'minColor':'#FFFFFF','maxColor':'#087E83'});note(cust,'A21:P21','Cohort retention | Blank = unobserved; zero = no returning customers')
# Scenario linked to selected Executive baseline
band(sc,'A1:J1','PROFITABILITY | Interactive scenario');note(sc,'A2:J2','Baseline follows Executive filters. Independent price, volume and cost changes; no elasticity model.')
sc.get_range('A:A').format.column_width=33;sc.get_range('B:B').format.column_width=20;sc.get_range('D:D').format.column_width=33;sc.get_range('E:E').format.column_width=20
for i,label in enumerate(['Selling price change','Sales volume change','Unit cost change'],5):val(sc,f'A{i}',label);val(sc,f'B{i}',0);sc.get_range(f'B{i}').format={'fill':'#FFF2C6','font':{'color':'#075B91','bold':True}};sc.get_range(f'B{i}').set_number_format(pct)
for i,(label,f) in enumerate([('Baseline revenue','=Executive!A7'),('Baseline COGS','=Executive!M11'),('Baseline profit','=B10-B11'),('Projected revenue','=B10*(1+B5)*(1+B6)'),('Projected COGS','=B11*(1+B7)*(1+B6)'),('Projected profit','=B13-B14'),('Projected margin','=IFERROR(B15/B13,0)'),('Profit change','=IFERROR(B15/B12-1,0)')],10):val(sc,f'A{i}',label);form(sc,f'B{i}',f);sc.get_range(f'B{i}').set_number_format(pct if i>=16 else money)
sc.get_range('A15:B17').format.fill=pale
note(sc,'A19:J19','Use changes above -100%; results are hypothetical, not forecasts. Zero revenue yields a displayed zero margin.')
sc.get_range('D5:E7').values=[['Scenario','Gross profit'],['Baseline',None],['Projected',None]];form(sc,'E6','=B12');form(sc,'E7','=B15');chart(sc,'bar','D5:E7','Baseline vs projected profit','D9','J18')
# Forecast history + selected naive model from phase 6
band(fc,'A1:P1','FORECAST | Historical six-month projection');note(fc,'A2:P2','Naive model | Historical origin January 2021 | WAPE 45.0% | Not a current forecast')
h=read(DATA/'MonthlyHistory.csv');forecast=[['Month','Observed revenue','Naive projection']]+[[r['Month'],float(r['EstimatedRevenueUSD']),None] for r in h]+[[f'2021-{m:02}',None,None] for m in range(2,8)];fc.get_range_by_indexes(4,0,len(forecast),3).values=forecast;head(fc,'A5:C5');fc.get_range('A:C').format.column_width=19;last=5+len(h)
for i in range(last+1,last+7):form(fc,f'C{i}',f'=$B${last}')
fc.get_range(f'B6:C{last+6}').set_number_format(money);chart(fc,'line',f'A5:C{last+6}','Observed monthly revenue and historical projection','E5','Q25')
# QA and provenance
band(qa,'A1:H1','CONTROL CHECKS | Source reconciliation');qa.get_range('A:A').format.column_width=32;qa.get_range('B:D').format.column_width=20;qa.get_range('A4:D4').values=[['Metric','Independent source','Cube total','Result']];head(qa,'A4:D4')
for i,(label,col,expected) in enumerate(zip(['Revenue','COGS','Gross profit','Units','Orders','Customers','Lines'],list('EFGHIJK'),total.values()),5):
 if label=='Customers':continue # distinct customers are not additive across years
 val(qa,f'A{i}',label);val(qa,f'B{i}',expected);form(qa,f'C{i}',f'=SUMIFS(DashboardCube!${col}$2:${col}${end},DashboardCube!$B$2:$B${end},"All",DashboardCube!$C$2:$C${end},"KPI")');form(qa,f'D{i}',f'=IF(ABS(B{i}-C{i})<0.01,"PASS","FAIL")');qa.get_range(f'B{i}:C{i}').set_number_format(money if i<8 else num)
note(qa,'A13:H13','Distinct customers across years cannot be summed. Orders are additive here only if order year is unique.')
# verify order year condition
assert len({(r['OrderNumber'],r['OrderDate'][:4]) for r in facts})==len(total.orders)
assert total.values()==[55755479.59,23092791.21,32662688.38,197757,26326,11887,62884]
band(src,'A1:J1','SOURCES | Definitions and navigation');src.get_range('A:A').format.column_width=27;src.get_range('B:B').format.column_width=90
for i,(k,v) in enumerate([('Executive','Year and channel selectors; market means customer country.'),('Customer','Full-history RFM and cohort snapshot from Phase 5.'),('Scenario','Editable percentage inputs; uses selected Executive baseline.'),('Forecast','Phase 6 naive model; excludes partial February 2021.'),('Checks','Additive control totals reconciled against full FactSales.'),('DashboardCube','Pre-aggregated year/channel/breakdown rows; do not sum across breakdowns or All + individual channels.'),('Source','Maven Analytics Global Electronics Retailer; project Phase 3 processed data.'),('Source URL','https://mavenanalytics.io/data-playground/global-electronics-retailer'),('Financial definition','Estimated revenue = quantity × USD list price; estimated gross profit = revenue less product cost.'),('Refresh','Rebuild using supplied script; no native Power Query connections or slicers in this workbook.')],4):val(src,f'A{i}',k);val(src,f'B{i}',v);src.get_range(f'B{i}').format.wrap_text=True;src.get_range(f'A{i}:B{i}').format.row_height=34
print(wb.inspect({'kind':'table','range':'Executive!A6:P12','include':'values,formulas','table_max_rows':7,'table_max_cols':16}).ndjson)
print(wb.inspect({'kind':'table','range':'Checks!A4:D12','include':'values,formulas','table_max_rows':9,'table_max_cols':4}).ndjson)
SpreadsheetFile.export_xlsx(wb).save(str(ROOT/'Retail_Executive_Dashboard.xlsx'))
try:wb.render({'sheet_name':'Executive','range':'A1:P31','scale':1}).save(str(ROOT/'dashboard_preview.png'))
except Exception as e:print('Preview unavailable',e)
print('COMPLETE',total.values(),len(rows))
