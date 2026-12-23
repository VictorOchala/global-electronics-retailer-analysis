from pathlib import Path
import json
p=Path(__file__).resolve().parent
f=p/'power-bi/Retail.SemanticModel/model.bim'
m=json.loads(f.read_text())
folder=str(p/'data').replace('"','""')
m['model']['expressions'][0]['expression']='"'+folder+'" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]'
f.write_text(json.dumps(m,indent=2))
print('DataFolder configured:',folder)
