#!/usr/bin/env python3
"""Generate the IP register workbook from canonical CSV files."""
# Build output is intentionally committed by the repository Actions workflow.
import argparse, csv, hashlib, sys
from datetime import datetime, timezone
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter

HERE=Path(__file__).resolve().parent
OUT=HERE/"IP-Knowledge-Asset-Register.xlsx"
DATASETS=[
("knowledge-assets.csv","Knowledge Assets","What assets exist and what is known about their rights?"),
("ownership-contributions.csv","Ownership & Contributions","Who contributed, and under what relationship?"),
("ai-provenance.csv","AI Provenance","How was AI-assisted work produced, reviewed and validated?"),
("licences-agreements.csv","Licences & Agreements","What permissions, restrictions and obligations apply?"),
("ip-rights.csv","IP Rights","Which rights or registrations may be relevant, and where?"),
("evidence-records.csv","Evidence Records","What evidence supports each important statement?"),
("sources.csv","Sources","Which sources inform the register?"),
("field-requirements-map.csv","Field Requirements","Why does each field exist and how authoritative is its basis?"),
("controlled-vocabularies.csv","Controlled Vocabularies","Which terms should be used consistently?")]
FRIENDLY={"asset_id":"Asset ID","asset_title":"Asset name","asset_description":"What it is","origin_or_likely_rights_holder":"Who may own it (unverified)","rights_status":"Rights position","asset_category":"Type of asset","project_workstream":"Project / workstream","verification_status":"Evidence / verification status","required_action":"Next action","responsible_owner":"Person responsible for review","source_ids":"Source IDs","field_name":"Technical field name","field_purpose":"What this field records","rationale_and_source_basis":"Why this field is included","authority_class":"Authority type","applicability_or_requirement_level":"Requirement level","canonical_url":"Official source link"}
GUIDES={"Knowledge Assets":"Start here. Give each asset a stable ID. Use cautious rights wording and record the next evidence or review action.","Ownership & Contributions":"A creator, author, inventor, contributor and legal owner are not automatically the same person.","AI Provenance":"Record safe metadata and references. Keep confidential prompts and raw outputs in approved private storage.","Licences & Agreements":"Summarise permissions and restrictions. The signed agreement remains authoritative.","IP Rights":"Record each right and territory separately. Check the relevant official register and record when it was checked.","Evidence Records":"Record what each item supports, its quality, reviewer and access restrictions.","Sources":"Distinguish legislation, guidance, official registers and internal decisions.","Field Requirements":"This is the audit trail explaining why the register asks for each field.","Controlled Vocabularies":"Use these terms consistently. Update the CSV before introducing a new term."}
def load_data():
 data={}
 for fn,sheet,desc in DATASETS:
  p=HERE/fn
  if not p.exists(): raise ValueError(f"Missing required CSV: {fn}")
  with p.open(encoding="utf-8-sig",newline="") as f:
   rd=csv.DictReader(f); headers=rd.fieldnames or []; rows=list(rd)
  if not headers or any(not h.strip() for h in headers) or len(headers)!=len(set(headers)): raise ValueError(f"{fn}: missing, blank or duplicate headers")
  for n,row in enumerate(rows,2):
   if None in row: raise ValueError(f"{fn}:{n}: too many values")
   if all(not (v or "").strip() for v in row.values()): raise ValueError(f"{fn}:{n}: blank row")
  data[sheet]=(headers,rows)
 return data
def validate(data):
 keys={"Knowledge Assets":"asset_id","Ownership & Contributions":"contribution_id","AI Provenance":"ai_event_id","Licences & Agreements":"agreement_id","IP Rights":"right_record_id","Evidence Records":"evidence_id","Sources":"source_id","Field Requirements":"field_id"}
 for sheet,key in keys.items():
  h,rows=data[sheet]
  if key not in h: raise ValueError(f"{sheet}: required key {key} missing")
  vals=[r[key].strip() for r in rows if (r.get(key) or "").strip()]
  if len(vals)!=len(set(vals)) or len(vals)!=len(rows): raise ValueError(f"{sheet}: {key} values must be present and unique")
 assets={r["asset_id"].strip() for r in data["Knowledge Assets"][1]}
 for sheet in ("Ownership & Contributions","AI Provenance","Licences & Agreements","IP Rights","Evidence Records"):
  h,rows=data[sheet]
  if "asset_id" in h:
   for n,r in enumerate(rows,2):
    a=(r.get("asset_id") or "").strip()
    if a and a not in assets: raise ValueError(f"{sheet}:{n}: unknown asset_id {a}")
 sources={r["source_id"].strip() for r in data["Sources"][1]}
 for n,r in enumerate(data["Field Requirements"][1],2):
  for s in (r.get("source_ids") or "").split(";"):
   if s.strip() and s.strip() not in sources: raise ValueError(f"Field Requirements:{n}: unknown source_id {s.strip()}")
def make_title(ws,name,subtitle,n):
 ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=max(n,1))
 c=ws.cell(1,1,name); c.fill=PatternFill("solid",fgColor="17324D"); c.font=Font(name="Aptos Display",size=18,bold=True,color="FFFFFF"); ws.row_dimensions[1].height=34
 ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=max(n,1))
 c=ws.cell(2,1,subtitle); c.fill=PatternFill("solid",fgColor="EAF2F5"); c.font=Font(name="Aptos",size=10,italic=True,color="243746"); c.alignment=Alignment(wrap_text=True,vertical="center"); ws.row_dimensions[2].height=34
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--check",action="store_true"); ap.add_argument("--output",type=Path,default=OUT); args=ap.parse_args()
 try: data=load_data(); validate(data)
 except Exception as e: print(f"VALIDATION FAILED: {e}",file=sys.stderr); return 1
 if args.check:
  print(f"PASS: {len(data)} CSV datasets validated.")
  for s,(h,r) in data.items(): print(f"  {s}: {len(r)} records, {len(h)} fields")
  return 0
 wb=Workbook(); start=wb.active; start.title="Start Here"; start.sheet_view.showGridLines=False
 make_title(start,"IP & Knowledge Asset Register","A practical guide to what we have, what we know, and what still needs checking.",6)
 intro=[("WHAT THIS IS","A set of linked registers for assets, contributors, AI-assisted work, agreements, rights, evidence and sources."),("HOW TO USE IT","Start with Knowledge Assets. Give each asset a stable ID, assign a reviewer and record the next action. Link related records using that Asset ID."),("EVIDENCE FIRST","Do not mark something as owned or verified merely because it is in this repository, was created with AI, or has a hash."),("IMPORTANT","This workbook does not create, transfer, register or prove IP rights. It is not legal advice or a chain-of-title opinion."),("KEEP IT SAFE","Never commit confidential prompts, raw AI outputs, customer or personal data, trade secrets, unpublished inventions, confidential agreements or legal advice."),("SOURCE OF TRUTH","CSV files are canonical. Edit the CSVs and regenerate this workbook. Do not maintain a separate hand-edited workbook."),("WHEN UNSURE","Use unverified or not assessed, explain the uncertainty and create a follow-up action. Never guess missing facts."),("GENERATED (UTC)",datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"))]
 for i,(a,b) in enumerate(intro,4):
  start.cell(i,1,a).font=Font(bold=True,color="147D83"); start.cell(i,2,b).font=Font(color="243746"); start.cell(i,2).alignment=Alignment(wrap_text=True,vertical="top"); start.merge_cells(start_row=i,start_column=2,end_row=i,end_column=6); start.row_dimensions[i].height=42 if len(b)>100 else 30
  if a in ("EVIDENCE FIRST","IMPORTANT","KEEP IT SAFE"):
   for col in range(1,7): start.cell(i,col).fill=PatternFill("solid",fgColor="FFF1CC")
 start.column_dimensions["A"].width=25
 for col in "BCDEF": start.column_dimensions[col].width=20
 start.freeze_panes="A4"
 dash=wb.create_sheet("Dashboard"); dash.sheet_view.showGridLines=False; make_title(dash,"Register at a glance","Record counts are not legal status or proof of completeness.",3)
 for j,v in enumerate(("REGISTER","RECORDS","WHAT IT TELLS YOU"),1):
  c=dash.cell(4,j,v); c.fill=PatternFill("solid",fgColor="245B78"); c.font=Font(bold=True,color="FFFFFF")
 for i,(fn,s,desc) in enumerate(DATASETS,5):
  dash.cell(i,1,s); dash.cell(i,2,f"=COUNTA('{s}'!A5:A1048576)"); dash.cell(i,3,desc).alignment=Alignment(wrap_text=True); dash.row_dimensions[i].height=30
 dash["A16"]="READ THIS"; dash["A16"].font=Font(bold=True,color="147D83"); dash.merge_cells("B16:F16"); dash["B16"]="An unverified record needs evidence review. An empty linked register means information has not yet been recorded, not that no rights or agreements exist."; dash["B16"].alignment=Alignment(wrap_text=True); dash.row_dimensions[16].height=42
 dash.column_dimensions["A"].width=30; dash.column_dimensions["B"].width=14; dash.column_dimensions["C"].width=65; dash.freeze_panes="A5"
 for fn,s,desc in DATASETS:
  headers,rows=data[s]; ws=wb.create_sheet(s); ws.sheet_view.showGridLines=False; make_title(ws,s,GUIDES.get(s,desc),len(headers))
  for j,h in enumerate(headers,1):
   c=ws.cell(4,j,FRIENDLY.get(h,h.replace("_"," ").capitalize())); c.fill=PatternFill("solid",fgColor="245B78"); c.font=Font(bold=True,color="FFFFFF",size=9); c.alignment=Alignment(wrap_text=True,vertical="center"); c.comment=Comment(f"Source CSV column: {h}","IP Register Generator")
  ws.row_dimensions[4].height=42
  for i,r in enumerate(rows,5):
   for j,h in enumerate(headers,1):
    v=r.get(h,""); c=ws.cell(i,j,v or None); c.font=Font(color="243746",size=9); c.alignment=Alignment(wrap_text=True,vertical="top"); c.border=Border(bottom=Side(style="hair",color="D6E0E5"))
    if (h.endswith("_url") or h=="canonical_url") and v.startswith(("https://","http://")): c.hyperlink=v; c.style="Hyperlink"
  ref=f"A4:{get_column_letter(len(headers))}{max(4+len(rows),5)}"; tab=Table(displayName="tbl"+"".join(x for x in s.title() if x.isalnum()),ref=ref); tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False); ws.add_table(tab)
  ws.freeze_panes="A5"; ws.sheet_view.zoomScale=85; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
  for j,h in enumerate(headers,1):
   vals=[len(h)]+[len(str(r.get(h,""))) for r in rows[:100]]; width=min(max(max(vals,default=12)+2,14),42)
   if h in ("notes","rationale_and_source_basis","implementation_notes","asset_description","contribution_description","human_modifications_summary"): width=38
   ws.column_dimensions[get_column_letter(j)].width=width
  for status in ("verification_status","review_status","human_review_status"):
   if status in headers:
    col=get_column_letter(headers.index(status)+1); dv=DataValidation(type="list",formula1='"unverified,verified,partially_verified,not_assessed,needs_review,not_applicable"',allow_blank=True); dv.prompt="Choose the status that matches the evidence."; dv.error="Use a controlled status value."; ws.add_data_validation(dv); dv.add(f"{col}5:{col}5000")
 manifest=wb.create_sheet("Build Manifest"); manifest.sheet_view.showGridLines=False; make_title(manifest,"Build manifest","Input hashes tie this workbook to the CSV snapshot used to generate it.",3)
 for j,v in enumerate(("INPUT CSV","SHA-256","RECORDS"),1):
  c=manifest.cell(4,j,v); c.fill=PatternFill("solid",fgColor="245B78"); c.font=Font(bold=True,color="FFFFFF")
 for i,(fn,s,_) in enumerate(DATASETS,5):
  manifest.cell(i,1,fn); manifest.cell(i,2,hashlib.sha256((HERE/fn).read_bytes()).hexdigest()); manifest.cell(i,3,len(data[s][1]))
 manifest.cell(16,1,"Generated (UTC)"); manifest.cell(16,2,datetime.now(timezone.utc).isoformat()); manifest.cell(17,1,"Canonical inputs"); manifest.cell(17,2,"CSV files in governance/ip-register/")
 manifest.column_dimensions["A"].width=38; manifest.column_dimensions["B"].width=70; manifest.column_dimensions["C"].width=14; manifest.freeze_panes="A5"
 wb.properties.title="IP and Knowledge Asset Register"; wb.properties.subject="Generated from canonical CSV registers"; wb.properties.creator="Product Engineering Lab"
 args.output.parent.mkdir(parents=True,exist_ok=True); wb.save(args.output); check=load_workbook(args.output,read_only=True)
 expected={"Start Here","Dashboard","Build Manifest"}|{s for _,s,_ in DATASETS}
 if set(check.sheetnames)!=expected: raise RuntimeError("Generated workbook has unexpected sheets")
 check.close(); print(f"Created and verified {args.output} ({len(expected)} sheets)."); return 0
if __name__=="__main__": raise SystemExit(main())
