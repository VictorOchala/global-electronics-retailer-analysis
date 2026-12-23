import csv, collections, pathlib, sys, json, math
from artifact_tool import Workbook, SpreadsheetFile
root=pathlib.Path(__file__).resolve().parent
source=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'phase2/data/processed/FactSales.csv'
m=collections.defaultdict(lambda:[0.,0.,0])
with source.open() as f:
 for r in csv.DictReader(f):
  a=m[r['OrderDate'][:7]]; a[0]+=float(r['EstimatedRevenueUSD']);a[1]+=float(r['EstimatedCOGSUSD']);a[2]+=int(r['Quantity'])
months=sorted(k for k in m if k<'2021-02'); assert len(months)==61
# rolling one-step evaluation on 2020 and Jan 2021, then fixed-origin six-step forecast
scores={}
for method in ('Naive','Seasonal naive','Trailing 3 mean'):
 pred=[]
 for i in range(48,61):
  v=[m[k][0] for k in months[:i]]; p=v[-1] if method=='Naive' else v[-12] if method=='Seasonal naive' else sum(v[-3:])/3
  pred.append(p)
 scores[method]=sum(abs(m[months[i]][0]-p) for i,p in zip(range(48,61),pred))/sum(m[k][0] for k in months[48:])
best=min(scores,key=scores.get)
w=Workbook.create(); money='$#,##0;[Red]($#,##0);"-"'; pct='0.0%;[Red](0.0%);"-"'
def sheet(name,title,headers,widths):
 s=w.worksheets.add(name); n=len(headers); end=chr(64+n);s.merge_cells(f'A1:{end}1');s.get_range('A1').values=[[title]];s.get_range(f'A1:{end}1').format={'fill':'#142E46','font':{'bold':True,'color':'#FFFFFF','size':16},'row_height':32};s.get_range_by_indexes(2,0,1,n).values=[headers];s.get_range_by_indexes(2,0,1,n).format={'fill':'#176B72','font':{'bold':True,'color':'#FFFFFF'},'row_height':26};
 for i,wd in enumerate(widths):s.get_range(f'{chr(65+i)}:{chr(65+i)}').format.column_width=wd
 s.freeze_panes.freeze_rows(3);return s
s=sheet('Readme','06 | Forecasting & scenario planning',['Item','Description'],[30,90]);s.get_range('A4:B12').values=[['Source','Phase 2 FactSales.csv; estimated USD values'],['Cutoff','January 2021 is the last complete calendar month'],['Excluded','February 2021 is partial; excluded from forecasting'],['Backtest','January 2020 to January 2021; rolling one-month predictions'],['Selection','Lowest weighted absolute percentage error (WAPE)'],['Forecast','February to July 2021; historical exercise, not current forecast'],['Scenario','2019 complete-year baseline; independent price, quantity and unit cost changes'],['Inputs','Blue cells on Scenario; enter changes as percentages'],['Limitations','No realised selling prices, demand elasticity or operating expenses']];s.get_range('B4:B12').format.wrap_text=True;s.get_range('A4:B12').format.row_height=32
s=sheet('Monthly','01 | Complete-month history',['Month','Revenue USD','COGS USD','Units'],[18,22,22,16]);s.get_range('A4:D64').values=[[k,*m[k]] for k in months];s.get_range('B4:C64').set_number_format(money)
s=sheet('Backtest','02 | Rolling-origin model comparison',['Month','Actual USD','Naive','Seasonal naive','Trailing 3 mean','AE naive','AE seasonal','AE mean'],[17,20,20,20,20,20,20,20]);
for i in range(13):
 r=4+i; h=52+i;s.get_range(f'A{r}:H{r}').formulas=[[f'=Monthly!A{h}',f'=Monthly!B{h}',f'=Monthly!B{h-1}',f'=Monthly!B{h-12}',f'=AVERAGE(Monthly!B{h-3}:B{h-1})',f'=ABS(B{r}-C{r})',f'=ABS(B{r}-D{r})',f'=ABS(B{r}-E{r})']]
s.get_range('B4:H16').set_number_format(money);s.get_range('A18').values=[['WAPE']];s.get_range('F18:H18').formulas=[['=SUM(F4:F16)/SUM(B4:B16)','=SUM(G4:G16)/SUM(B4:B16)','=SUM(H4:H16)/SUM(B4:B16)']];s.get_range('F18:H18').set_number_format(pct);s.get_range('A20:B20').values=[['Selected model',best]]
s=sheet('Forecast','03 | Six-month fixed-origin forecast',['Month','Forecast USD','Model'],[18,25,25]);
for i in range(6):
 r=4+i;s.get_range(f'A{r}').values=[[f'2021-{i+2:02d}']];s.get_range(f'C{r}').values=[[best]]; formula='=Monthly!B64' if best=='Naive' else f'=Monthly!B{53+i}' if best=='Seasonal naive' else '=AVERAGE(Monthly!B62:B64)' if i==0 else '=AVERAGE(Monthly!B63:B64,B4)' if i==1 else '=AVERAGE(Monthly!B64,B4:B5)' if i==2 else f'=AVERAGE(B{r-3}:B{r-1})';s.get_range(f'B{r}').formulas=[[formula]]
s.get_range('B4:B10').set_number_format(money);s.get_range('A10').values=[['Total']];s.get_range('B10').formulas=[['=SUM(B4:B9)']];c=s.charts.add('line',s.get_range('A3:B9'));c.title_text='Forecast revenue | USD';c.set_position('E3','L17')
s=sheet('Scenario','04 | Interactive gross profit simulator',['Metric','Baseline','Scenario','Change'],[32,22,22,22]);s.get_range('A4:A10').values=[[x] for x in ['Revenue USD','COGS USD','Gross profit USD','Gross margin','Units','Average selling price','Average unit cost']];s.get_range('B4:B5').formulas=[['=SUM(Monthly!B40:B51)'],['=SUM(Monthly!C40:C51)']];s.get_range('B6:B10').formulas=[['=B4-B5'],['=B6/B4'],['=SUM(Monthly!D40:D51)'],['=B4/B8'],['=B5/B8']];s.get_range('A13:B16').values=[['Editable assumptions','Change'],['Selling price',0.03],['Sales volume',-0.02],['Unit cost',0.04]];s.get_range('B14:B16').format={'fill':'#FFF2CC','font':{'color':'#0000FF'}};s.get_range('B14:B16').set_number_format(pct);s.get_range('C4:C10').formulas=[['=C8*C9'],['=C8*C10'],['=C4-C5'],['=IF(C4=0,0,C6/C4)'],['=B8*(1+$B$15)'],['=B9*(1+$B$14)'],['=B10*(1+$B$16)']];s.get_range('D4:D10').formulas=[[f'=C{i}-B{i}'] for i in range(4,11)];s.get_range('B4:D6').set_number_format(money);s.get_range('B7:D7').set_number_format(pct);s.get_range('B8:D8').set_number_format('#,##0');s.get_range('B9:D10').set_number_format('$#,##0.00');s.get_range('A18').values=[['Input validity']];s.get_range('B18').formulas=[['=IF(MIN(B14:B16)<-1,"INVALID","OK")']];s.get_range('A20').values=[['Break-even volume change']];s.get_range('B20').formulas=[['=IF(C9>C10,B6/(B8*(C9-C10))-1,"Not feasible")']];s.get_range('B20').set_number_format(pct)
s=sheet('Sensitivity','05 | Gross profit sensitivity (USD)',['Volume / price','-10%','-5%','0%','5%','10%'],[24,22,22,22,22,22]);s.get_range('B4:F4').values=[[-.1,-.05,0,.05,.1]];s.get_range('A5:A9').values=[[v] for v in [-.2,-.1,0,.1,.2]];s.get_range('B4:F4').set_number_format(pct);s.get_range('A5:A9').set_number_format(pct);s.get_range('B5:F9').formulas=[[f'=Scenario!$B$8*(1+$A{r})*(Scenario!$B$9*(1+{c}$4)-Scenario!$C$10)' for c in 'BCDEF'] for r in range(5,10)];s.get_range('B5:F9').set_number_format(money);s.get_range('B5:F9').conditional_formats.add_color_scale({'minColor':'#FECACA','midColor':'#FFFFFF','maxColor':'#99D8BD'});s.get_range('A12').values=[['Unit cost uses Scenario B16']]
print(w.inspect({'kind':'table','range':'Scenario!A3:D10','include':'values,formulas','table_max_rows':10,'table_max_cols':4}).ndjson);print(w.inspect({'kind':'match','search_term':'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A','options':{'use_regex':True,'max_results':20}}).ndjson)
SpreadsheetFile.export_xlsx(w).save(str(root/'Retail_Forecast_Scenarios.xlsx'))
try:w.render({'sheet_name':'Scenario','range':'A1:D20','scale':1}).save(str(root/'scenario_preview.png'))
except Exception as e: print('Render:',e)
with (root/'MonthlyHistory.csv').open('w',newline='') as f:
 a=csv.writer(f);a.writerow(['Month','EstimatedRevenueUSD','EstimatedCOGSUSD','Units']);a.writerows([[k,*m[k]] for k in months])
(root/'metrics.json').write_text(json.dumps({'wape':scores,'selected':best,'months':len(months),'excluded_partial_month':m['2021-02'],'baseline_2019':[sum(m[k][i] for k in months if k.startswith('2019')) for i in range(3)]},indent=2));print(scores,best)
