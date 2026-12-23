from pathlib import Path
import csv,json,shutil,re,uuid,zipfile,collections,decimal
p=Path(__file__).resolve().parent; base_dir=p.parent; p.mkdir(exist_ok=True)
for d in ['data','documentation','power_query','power-bi']: (p/d).mkdir(exist_ok=True)
for f in (base_dir/'phase3/data').glob('*.csv'): shutil.copy(f,p/'data')
for n in ['CustomerRFM','CohortRetention']: shutil.copy(base_dir/'phase5'/(n+'.csv'),p/'data')
shutil.copy(base_dir/'phase6/MonthlyHistory.csv',p/'data')
# long cohort, nulls preserved, weighted retention via sum retained / sum eligible
with open(p/'data/CohortRetention.csv') as f,open(p/'data/CohortLong.csv','w') as o:
 w=csv.writer(o);w.writerow(['Cohort','MonthOffset','CohortSize','RetainedCustomers'])
 for r in csv.DictReader(f):
  for i in range(13):
   if r['M'+str(i)]!='': w.writerow([r['Cohort'],i,r['Size'],round(float(r['M'+str(i)])*int(r['Size']))])
for n in ['PriceChange','VolumeChange','CostChange']:
 with open(p/'data'/f'{n}.csv','w') as f:
  f.write('Change\n'+'\n'.join(str(i/100) for i in range(-20,21,5))+'\n')
# import type rules
ints=set('OrderNumber LineItem CustomerKey StoreKey ProductKey Quantity DeliveryDays Year Quarter MonthNumber IsObservedDate AgeAtCutoff SquareMeters RecencyDays DistinctOrders RScore FScore MScore MonthOffset CohortSize RetainedCustomers Units'.split())
dates=set('OrderDate DeliveryDate Date OpenDate LastOrder'.split()); nums=set('Exchange UnitPriceUSD UnitCostUSD EstimatedRevenueUSD EstimatedCOGSUSD EstimatedGrossProfitUSD EstimatedRevenueLocal RevenueUSD ProfitUSD Change'.split())
tables=['FactSales','DimCustomer','DimProduct','DimStore','DimDate','CustomerRFM','CohortLong','MonthlyHistory','PriceChange','VolumeChange','CostChange']
fields={}; measures={}; models=[]
for n in tables:
 with open(p/'data'/f'{n}.csv') as f: cols=next(csv.reader(f))
 fields[n]=cols
 typ=lambda c: ('int64','Int64.Type') if c in ints else ('dateTime','type date') if c in dates else ('double','type number') if c in nums else ('string','type text')
 m='let\n    Source = Csv.Document(File.Contents(DataFolder & "\\'+n+'.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),\n    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),\n    Typed = Table.TransformColumnTypes(Headers, {'+', '.join('{"'+c+'", '+typ(c)[1]+'}' for c in cols)+'}, "en-US")\nin\n    Typed'
 (p/'power_query'/f'{n}.m').write_text(m)
 cs=[]
 for c in cols:
  t=typ(c)[0]; col={'name':c,'dataType':t,'sourceColumn':c,'summarizeBy':'none'}
  if t=='dateTime':col['formatString']='yyyy-MM-dd'
  if c=='Change':col['formatString']='0%'
  if c.endswith('USD'):col['formatString']='$#,0.00'
  if n=='DimDate' and c=='MonthName':col['sortByColumn']='MonthNumber'
  if n=='DimDate' and c=='Date':col['isKey']=True
  cs.append(col)
 tab={'name':n,'columns':cs,'partitions':[{'name':n,'mode':'import','source':{'type':'m','expression':m.splitlines()}}]}
 if n=='DimDate':tab['dataCategory']='Time'
 models.append(tab)
base=(base_dir/'phase3/documentation/DAX_Measures.md').read_text().split('```dax\n')[1].split('```')[0]
for line in base.strip().splitlines():
 name,expr=line.split(' = ',1);measures[name]=('FactSales',expr)
extra={'Repeat Customers':('FactSales','COUNTROWS(FILTER(VALUES(FactSales[CustomerKey]), CALCULATE(DISTINCTCOUNT(FactSales[OrderNumber])) > 1))'),'Repeat Customer Rate':('FactSales','DIVIDE([Repeat Customers], [Active Customers])'),'RFM Customers':('CustomerRFM','COUNTROWS(CustomerRFM)'),'RFM Revenue USD':('CustomerRFM','SUM(CustomerRFM[RevenueUSD])'),'RFM Profit USD':('CustomerRFM','SUM(CustomerRFM[ProfitUSD])'),'Cohort Retention':('CohortLong','DIVIDE(SUM(CohortLong[RetainedCustomers]), SUM(CohortLong[CohortSize]))'),'Scenario Revenue USD':('FactSales','[Estimated Revenue USD] * (1 + SELECTEDVALUE(PriceChange[Change], 0)) * (1 + SELECTEDVALUE(VolumeChange[Change], 0))'),'Scenario COGS USD':('FactSales','[Estimated COGS USD] * (1 + SELECTEDVALUE(CostChange[Change], 0)) * (1 + SELECTEDVALUE(VolumeChange[Change], 0))'),'Scenario Profit USD':('FactSales','[Scenario Revenue USD] - [Scenario COGS USD]'),'Scenario Margin':('FactSales','DIVIDE([Scenario Profit USD], [Scenario Revenue USD])'),'Scenario Profit Change':('FactSales','DIVIDE([Scenario Profit USD] - [Estimated Gross Profit USD], [Estimated Gross Profit USD])')}
measures.update(extra)
for n,(t,e) in measures.items():
 fmt='$#,0.00;($#,0.00)' if n.endswith('USD') else '0.0%' if any(x in n for x in ['Margin','Rate','Share','YoY','Retention','Profit Change']) else '0.00' if 'Average Delivery' in n or 'Units per Order' in n else '#,0'
 next(x for x in models if x['name']==t).setdefault('measures',[]).append({'name':n,'expression':e,'formatString':fmt})
root=p/'power-bi'; sm=root/'Retail.SemanticModel'; rp=root/'Retail.Report'; df=rp/'definition'; schema='https://developer.microsoft.com/json-schemas/fabric/'
def dump(path,obj):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(obj,indent=2)+'\n')
rels=[{'name':str(uuid.uuid5(uuid.NAMESPACE_DNS,'Retail'+a)), 'fromTable':'FactSales','fromColumn':b,'toTable':a,'toColumn':c,'crossFilteringBehavior':'oneDirection'} for a,b,c in [('DimCustomer','CustomerKey','CustomerKey'),('DimProduct','ProductKey','ProductKey'),('DimStore','StoreKey','StoreKey'),('DimDate','OrderDate','Date')]]
model={'name':'Retail','compatibilityLevel':1600,'model':{'culture':'en-US','defaultPowerBIDataSourceVersion':'powerBI_V3','tables':models,'relationships':rels,'expressions':[{'name':'DataFolder','kind':'m','expression':'"C:\\REPLACE_ME\\data" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]'}],'annotations':[{'name':'__PBI_TimeIntelligenceEnabled','value':'0'}]}}
dump(sm/'model.bim',model);dump(sm/'definition.pbism',{'version':'1.0','settings':{}})
dump(root/'Retail.pbip',{'version':'1.0','artifacts':[{'report':{'path':'Retail.Report'}}],'settings':{'enableAutoRecovery':True}})
dump(rp/'definition.pbir',{'$schema':schema+'item/report/definitionProperties/2.0.0/schema.json','version':'4.0','datasetReference':{'byPath':{'path':'../Retail.SemanticModel'}}})
pre=schema+'item/report/definition/'
dump(df/'version.json',{'$schema':pre+'version/1.0.0/schema.json','version':'2.0.0'})
dump(df/'report.json',{'$schema':pre+'report/3.1.0/schema.json','themeCollection':{'baseTheme':{'name':'CY25SU12','reportVersionAtImport':{'visual':'2.5.0','report':'3.1.0','page':'2.3.0'},'type':'SharedResources'}},'resourcePackages':[{'name':'SharedResources','type':'SharedResources','items':[{'name':'CY25SU12','path':'BaseThemes/CY25SU12.json','type':'BaseTheme'}]}]})
pageids=[]; layout=[]
def page(title):
 id=uuid.uuid5(uuid.NAMESPACE_DNS,title).hex[:20];pageids.append(id);folder=df/'pages'/id;dump(folder/'page.json',{'$schema':pre+'page/2.0.0/schema.json','name':id,'displayName':title,'displayOption':'FitToPage','height':720,'width':1280});return folder,title

def col(t,c):assert c in fields[t];return ('Column',t,c)
def mea(n):return ('Measure',measures[n][0],n)
def visual(pg,typ,title,x,y,w,h,**roles):
 folder,pagename=pg;id=uuid.uuid5(uuid.NAMESPACE_DNS,pagename+title).hex[:20];q={}
 for role,items in roles.items():
  q[role]={'projections':[{'field':{k:{'Expression':{'SourceRef':{'Entity':t}},'Property':c}},'queryRef':t+'.'+c} for k,t,c in items]}
 obj={'$schema':pre+'visualContainer/2.0.0/schema.json','name':id,'position':{'x':x,'y':y,'z':len(layout)*1000,'height':h,'width':w,'tabOrder':len(layout)*1000},'visual':{'visualType':typ,'query':{'queryState':q},'drillFilterOtherVisuals':True,'visualContainerObjects':{'title':[{'properties':{'show':{'expr':{'Literal':{'Value':'true'}}},'text':{'expr':{'Literal':{'Value':"'"+title+"'"}}}}}]}}}
 dump(folder/'visuals'/id/'visual.json',obj);layout.append([pagename,title,typ, '; '.join(r+': '+', '.join(t+'['+c+']' for _,t,c in items) for r,items in roles.items()),x,y,w,h])
def card(pg,n,x,y,w=240):visual(pg,'card',n,x,y,w,112,Values=[mea(n)])
def slicer(pg,t,c,x,y,w=220):visual(pg,'slicer',c,x,y,w,92,Values=[col(t,c)])
def chart(pg,typ,title,t,c,ms,x,y,w,h):visual(pg,typ,title,x,y,w,h,Category=[col(t,c)],Y=[mea(m) for m in ms])
pg=page('01 Executive performance');slicer(pg,'DimDate','Year',20,15);slicer(pg,'DimStore','Channel',260,15)
for i,n in enumerate(['Estimated Revenue USD','Estimated Gross Profit USD','Estimated Gross Margin','Orders','Active Customers']):card(pg,n,20+i*250,120)
chart(pg,'lineChart','Monthly estimated revenue and profit','DimDate','YearMonth',['Estimated Revenue USD','Estimated Gross Profit USD'],20,250,820,450);chart(pg,'barChart','Gross profit by category','DimProduct','Category',['Estimated Gross Profit USD'],855,250,405,450)
pg=page('02 Product and market');slicer(pg,'DimDate','Year',20,15);slicer(pg,'DimProduct','Category',260,15);slicer(pg,'DimStore','Channel',500,15)
chart(pg,'barChart','Estimated revenue by category','DimProduct','Category',['Estimated Revenue USD'],20,120,610,280);chart(pg,'barChart','Gross margin by category','DimProduct','Category',['Estimated Gross Margin'],645,120,615,280);chart(pg,'barChart','Gross profit by store country','DimStore','Country',['Estimated Gross Profit USD'],20,415,610,285);chart(pg,'barChart','Revenue by customer country','DimCustomer','Country',['Estimated Revenue USD'],645,415,615,285)
pg=page('03 Customer intelligence (snapshot)');card(pg,'RFM Customers',20,20);card(pg,'RFM Revenue USD',270,20);card(pg,'RFM Profit USD',520,20)
chart(pg,'barChart','Customers by RFM segment','CustomerRFM','Segment',['RFM Customers'],20,150,610,250);chart(pg,'barChart','Revenue by RFM segment','CustomerRFM','Segment',['RFM Revenue USD'],645,150,615,250);chart(pg,'lineChart','Weighted retention by month offset','CohortLong','MonthOffset',['Cohort Retention'],20,415,1240,285)
pg=page('04 Channel and delivery');slicer(pg,'DimDate','Year',20,15);card(pg,'Average Delivery Days per Line',260,15,320);card(pg,'Online Revenue Share',600,15,280)
chart(pg,'lineChart','Delivery days by month (line-weighted)','DimDate','YearMonth',['Average Delivery Days per Line'],20,150,1240,270);chart(pg,'barChart','Revenue by channel','DimStore','Channel',['Estimated Revenue USD'],20,435,610,265);chart(pg,'barChart','Orders by channel','DimStore','Channel',['Orders'],645,435,615,265)
pg=page('05 Scenario simulator');slicer(pg,'DimDate','Year',20,15);slicer(pg,'PriceChange','Change',260,15);slicer(pg,'VolumeChange','Change',500,15);slicer(pg,'CostChange','Change',740,15)
# distinguish slicer titles
for i,n in enumerate(['Estimated Revenue USD','Scenario Revenue USD','Estimated Gross Profit USD','Scenario Profit USD','Scenario Margin']):card(pg,n,20+i*250,125)
chart(pg,'clusteredColumnChart','Baseline and scenario profit by category','DimProduct','Category',['Estimated Gross Profit USD','Scenario Profit USD'],20,260,1240,440)
dump(df/'pages'/'pages.json',{'$schema':pre+'pagesMetadata/1.0.0/schema.json','pageOrder':pageids,'activePageName':pageids[0]})
# correct scenario slicer title collision and same ID: rebuild unique titles manually below
# layout includes duplicate titles but each role needs separate visual file
pgfolder=df/'pages'/pageids[-1]
for n,x in [('PriceChange',260),('VolumeChange',500),('CostChange',740)]:visual((pgfolder,'05 Scenario simulator'),'slicer',n.replace('Change',' change'),x,15,220,92,Values=[col(n,'Change')])
old=pgfolder/'visuals'/uuid.uuid5(uuid.NAMESPACE_DNS,'05 Scenario simulatorChange').hex[:20];shutil.rmtree(old);layout=[l for l in layout if not(l[0]=='05 Scenario simulator' and l[1]=='Change')]
with open(p/'documentation'/'Visual_Build_Spec.csv','w') as f:w=csv.writer(f);w.writerow(['Page','Title','Type','Fields','X','Y','Width','Height']);w.writerows(layout)
(p/'documentation'/'DAX_Measures.md').write_text('# Measures\n\nCreate each separately in its specified home table.\n\n'+'\n'.join(f'## {t}\n```dax\n{n} = {e}\n```\n' for n,(t,e) in measures.items()))
dump(p/'Retail_Theme.json',{'name':'Retail Intelligence','dataColors':['#147D78','#244A73','#D39A39','#71869B','#8359A5','#B75053'],'background':'#F4F7FA','foreground':'#172C43','tableAccent':'#147D78'})
# independent checks
with open(p/'data/FactSales.csv') as f: rows=list(csv.DictReader(f))
D=decimal.Decimal; rev=sum(D(r['EstimatedRevenueUSD']) for r in rows); cost=sum(D(r['EstimatedCOGSUSD']) for r in rows)
checks={'rows':len(rows),'orders':len({r['OrderNumber'] for r in rows}),'units':sum(int(r['Quantity']) for r in rows),'customers':len({r['CustomerKey'] for r in rows}),'revenue':str(rev),'cost':str(cost),'profit':str(rev-cost),'relationships':len(rels),'measures':len(measures),'visuals':len(layout),'pages':len(pageids)}
assert (len(rows),checks['orders'],checks['units'])==(62884,26326,197757)
assert abs(rev-D('55755479.59'))<D('.01')
for r in rels:
 with open(p/'data'/ (r['toTable']+'.csv')) as f: keys=[x[r['toColumn']] for x in csv.DictReader(f)]
 assert len(set(keys))==len(keys) and set(x[r['fromColumn']] for x in rows)<=set(keys)
dump(p/'documentation'/'Validation.json',checks)
(p/'configure_path.py').write_text('''from pathlib import Path\nimport json\np=Path(__file__).resolve().parent\nf=p/'power-bi/Retail.SemanticModel/model.bim'\nm=json.loads(f.read_text())\nfolder=str(p/'data').replace('"','""')\nm['model']['expressions'][0]['expression']='"'+folder+'" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]'\nf.write_text(json.dumps(m,indent=2))\nprint('DataFolder configured:',folder)\n''')
(root/'.gitignore').write_text('**/.pbi/localSettings.json\n**/.pbi/cache.abf\n')
print(checks)
