#!/usr/bin/env python3
"""Rebuild Mechanics Masterwork from verified handoff ZIPs; preserve inputs."""
from __future__ import annotations
import argparse,csv,hashlib,json,re,shutil,subprocess,zipfile
from datetime import datetime,timezone
from pathlib import Path
from pypdf import PdfReader,PdfWriter
from pypdf.generic import RectangleObject
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle
LIMIT=int(24.99*1024*1024)
INK=colors.HexColor("#171717");MID=colors.HexColor("#595959");RULE=colors.HexColor("#b7b7b7");PALE=colors.HexColor("#f1f1ee")
def run(cmd): print("+"," ".join(map(str,cmd)),flush=True);subprocess.run(list(map(str,cmd)),check=True)
def fit_page_to_a4(page):
 # Call only after the page has been attached to its destination PdfWriter.
 p=page
 src_w=float(p.mediabox.width);src_h=float(p.mediabox.height)
 dst_w=float(A4[0]);dst_h=float(A4[1])
 scale=min(dst_w/src_w,dst_h/src_h)
 dx=(dst_w-src_w*scale)/2
 dy=(dst_h-src_h*scale)/2
 p.add_transformation((scale,0,0,scale,dx,dy))
 box=RectangleObject((0,0,dst_w,dst_h))
 p.mediabox=box
 p.cropbox=RectangleObject((0,0,dst_w,dst_h))
 return p

def digest(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def unzip_checked(z,out):
 with zipfile.ZipFile(z) as f:
  bad=f.testzip()
  if bad:raise RuntimeError("Corrupt ZIP member "+bad)
  f.extractall(out)
def handoff_root(p):
 x=list(p.rglob("Mechanics_Masterwork_Handoff"))
 if x:return x[0]
 x=list(p.rglob("split_archive"))
 if x:return x[0].parent
 raise RuntimeError("Handoff root not found")
def segments(*roots):
 x=[]
 for root in roots:
  for p in root.rglob("*.pdf"):
   m=re.search(r"PAGES[_ -](\d+)[_ -]+(\d+)",p.name,re.I)
   if m:x.append((int(m.group(1)),int(m.group(2)),p))
 x.sort(key=lambda z:z[0]);n=1
 for a,b,p in x:
  if a!=n:raise RuntimeError(f"Page gap/overlap at {p.name}; expected {n}, got {a}")
  n=b+1
 if n!=284:raise RuntimeError(f"Expected page coverage 1-283, got 1-{n-1}")
 return [z[2] for z in x]
def font(q):
 p=subprocess.check_output(["fc-match","-f","%{file}",q],text=True).strip()
 if not p or not Path(p).exists():raise RuntimeError("Missing font "+q)
 return p
def setup_fonts():
 d={"Lora":font("Lora"),"AsanaMath":font("Asana Math"),"DejaVuSans":font("DejaVu Sans")}
 for n in ["Lora","DejaVuSans"]:pdfmetrics.registerFont(TTFont(n,d[n]))
 return d
def frontmatter(path,audit_summary):
 s={"h1":ParagraphStyle("h1",fontName="Lora",fontSize=17,leading=20,textColor=INK,spaceAfter=7),"h2":ParagraphStyle("h2",fontName="Lora",fontSize=11,leading=13,textColor=INK,spaceBefore=5,spaceAfter=3),"b":ParagraphStyle("b",fontName="Lora",fontSize=9,leading=11.5,textColor=INK,spaceAfter=4),"sm":ParagraphStyle("sm",fontName="Lora",fontSize=7.5,leading=9,textColor=MID),"title":ParagraphStyle("title",fontName="Lora",fontSize=27,leading=30,textColor=INK),"sub":ParagraphStyle("sub",fontName="Lora",fontSize=12,leading=15,textColor=MID),"th":ParagraphStyle("th",fontName="Lora",fontSize=8,leading=9,textColor=INK),"td":ParagraphStyle("td",fontName="Lora",fontSize=7.5,leading=9,textColor=INK)}
 def hf(c,doc):
  if doc.page>1:
   w,h=A4;c.saveState();c.setStrokeColor(RULE);c.setLineWidth(.4);c.line(40*mm,h-17*mm,w-40*mm,h-17*mm);c.setFont("Lora",7);c.setFillColor(MID);c.drawString(40*mm,h-13.8*mm,"FIVE-UNIT PHYSICS / MECHANICS MASTERWORK");c.drawRightString(w-40*mm,h-13.8*mm,"2027 WORKING EDITION");c.line(40*mm,15*mm,w-40*mm,15*mm);c.drawCentredString(w/2,10*mm,str(doc.page));c.restoreState()
 story=[Spacer(1,34*mm),Paragraph("FIVE-UNIT PHYSICS",s["sm"]),Paragraph("MECHANICS<br/>MASTERWORK",s["title"]),Paragraph("A mastery-oriented working collection for classical mechanics",s["sub"]),Spacer(1,14*mm),Paragraph("Core mechanics  ·  Bagrut preparation  ·  Advanced problem solving",s["b"]),Spacer(1,92*mm),Paragraph("2027  /  COMPLETE WORKING EDITION",s["h2"]),Paragraph("Consolidated from the verified project handoff. Editorial and release audits remain active.",s["sm"]),PageBreak(),
 Paragraph("How to use this book",s["h1"]),Paragraph("For each problem: define the system, choose a reference frame, state the sign convention, draw the forces where relevant, select the physical principle, solve symbolically where possible, substitute values, and check units and limiting cases.",s["b"]),Paragraph("Make the physical model visible. Ask which forces are external, whether momentum is conserved for the selected system, whether non-conservative work is present, and what a graph's slope or signed area represents. A final number alone is not a complete solution.",s["b"]),Paragraph("Difficulty labels",s["h2"]),Paragraph('<font name="DejaVuSans">★</font> Basic  ·  <font name="DejaVuSans">★★</font> Standard  ·  <font name="DejaVuSans">★★★</font> Bagrut  ·  <font name="DejaVuSans">★★★★★</font> Extreme challenge. There is no four-star tier. Difficulty measures reasoning demand, not problem length.',s["b"]),PageBreak(),
 Paragraph("2027 examination focus and wider mastery",s["h1"]),Paragraph("The 2027 Physics Supervisor circular (16 August 2026), Annex 2, printed page 14, excludes the entire Simple Harmonic Motion chapter from the 2027 written-exam focus. Keep SHM in separately labelled enrichment. The circular separately expects full-course mastery including SHM for final research projects.",s["b"]),Paragraph("The working core pathway is organized around kinematics, dynamics, two-dimensional and relative motion, circular motion and gravitation, mechanical energy, and momentum and impulse. This is a provisional topic-family structure; the complete positive 2027 subtopic matrix is still being verified. Advanced rotation, rolling, engineering mechanics, fluids and elasticity remain clearly labelled extensions unless official scope evidence confirms otherwise.",s["b"]),Paragraph("For the independently written companion set, use SI units and g = 10.0 m/s² unless the question states otherwise. Neglect air resistance and use ideal strings/pulleys only when stated. Keep source-solution conventions separate from Bagrut approximations.",s["b"]),Paragraph("Official circular: https://ptc.weizmann.ac.il/_Uploads/dbsAttachedFiles/Hozer_1_2027_Ver16.pdf",s["sm"]),PageBreak(),
 Paragraph("Structure and page map",s["h1"]),Paragraph("The original archive's internal page labels are preserved. Combined page ranges include this six-page front matter and the correction insert.",s["sm"])]
 rows=[[Paragraph("Pages",s["th"]),Paragraph("Collection",s["th"]),Paragraph("Editorial status",s["th"])],[Paragraph("7–197",s["td"]),Paragraph("Consolidated core archive",s["td"]),Paragraph("Legacy questions and solutions; individual audit open.",s["td"])],[Paragraph("198–226",s["td"]),Paragraph("Advanced mechanics, Part II",s["td"]),Paragraph("48 advanced problems and linked tasks.",s["td"])],[Paragraph("227–241",s["td"]),Paragraph("Integrated challenges",s["td"]),Paragraph("20 multi-stage challenges.",s["td"])],[Paragraph("242–265",s["td"]),Paragraph("Additional challenges",s["td"]),Paragraph("48 further challenges; audit open.",s["td"])],[Paragraph("266–284",s["td"]),Paragraph("142 original companion problems",s["td"]),Paragraph("Independent counterparts mapped to source-bank IDs.",s["td"])],[Paragraph("285–286",s["td"]),Paragraph("Companion corrections",s["td"]),Paragraph("Corrections and clarifications.",s["td"])],[Paragraph("287–291",s["td"]),Paragraph("Applied mechanics",s["td"]),Paragraph("11 applied mechanics problems.",s["td"])]]
 t=Table(rows,colWidths=[25*mm,48*mm,84*mm],repeatRows=1);t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("BACKGROUND",(0,0),(-1,0),PALE),("LINEBELOW",(0,0),(-1,0),.6,INK),("LINEBELOW",(0,1),(-1,-1),.3,RULE),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
 story += [t,Spacer(1,4*mm),Paragraph("Count caution",s["h2"]),Paragraph("The archive's inherited headline of 829 prompts has not been reconciled into 829 unique, complete and independently verified problems. It is a source-archive count, not a final-approved question count.",s["b"]),PageBreak(),
 Paragraph("Sources, provenance and rights",s["h1"]),Paragraph("The 142-item human-authored candidate bank is preserved as source metadata and internal editorial reference. The companion section contains independently written counterparts and does not reproduce the source statements or source diagrams. Exact reuse of third-party content requires prior permission or a suitable licence.",s["b"]),Paragraph("Schaum's Outline informs progression from mathematical foundations and elementary motion to dynamics, energy, momentum and rotational mechanics. Its wording, worked solutions and diagrams are not copied.",s["b"]),Paragraph("A question is called an official Bagrut question only after checking the exact Ministry paper, year, session, form and question number. New practice with similar skills is Bagrut-style, not an official reproduction.",s["b"]),Paragraph("Diagram policy",s["h2"]),Paragraph("The diagram archive records 91 tasks: 14 marked complete and 77 blocked. Supplied assets remain quarantined until matched to a question, checked for physics and labels, inspected at print size and cleared for redistribution. Repository presence does not establish rights.",s["b"]),PageBreak(),
 Paragraph("Editorial status and release gates",s["h1"]),Paragraph("This is a consolidated working edition, not a perfection-certified final. It preserves the supplied archive and adds 142 independently written companion problems and a correction insert. It does not claim every inherited answer, diagram or problem has been re-solved.",s["b"]),Paragraph(f"The current register contains {audit_summary['screened']} individually screened candidates out of {audit_summary['total']}: {audit_summary['KEEP']} preliminary KEEP, {audit_summary['IMPROVE']} IMPROVE, {audit_summary['RECONSTRUCT / BLOCKED']} RECONSTRUCT/BLOCKED and {audit_summary['REJECT']} REJECT; {audit_summary['PENDING']} remain pending. All dispositions are provisional; rights, source-solution comparison and final approval remain open.",s["b"]),Paragraph("Release gates: every candidate dispositioned; every retained problem independently solved; values and units checked; each diagram mapped and rights-cleared; 2027 curriculum scope verified; official exam provenance confirmed; all pages inspected at print size; embedded fonts checked; question and solution IDs reconciled.",s["b"]),Paragraph("Typography",s["h2"]),Paragraph("The design authority is 471 Math Masterwork Volume I: A4 portrait, Lora prose, Asana Math, compact academic hierarchy, fine separators, quiet headers and footers, and small uniform diagrams. The original archive pages retain their source fonts; this wrapper is not a full re-typesetting of inherited pages.",s["b"]),Paragraph("Successful compilation, upload or page count is not a substitute for editorial quality.",s["b"])]
 SimpleDocTemplate(str(path),pagesize=A4,leftMargin=40*mm,rightMargin=40*mm,topMargin=25*mm,bottomMargin=23*mm,title="Mechanics Masterwork 2027 — Complete Working Edition").build(story,onFirstPage=hf,onLaterPages=hf)
def errata(path):
 st={"h1":ParagraphStyle("e1",fontName="Lora",fontSize=16,leading=19,textColor=INK,spaceAfter=8),"h2":ParagraphStyle("e2",fontName="Lora",fontSize=10,leading=12,textColor=INK,spaceBefore=4,spaceAfter=2),"b":ParagraphStyle("eb",fontName="Lora",fontSize=8.7,leading=11,textColor=INK,spaceAfter=5),"sm":ParagraphStyle("es",fontName="Lora",fontSize=7.4,leading=9,textColor=MID)}
 story=[Paragraph("Companion-bank corrections",st["h1"]),Paragraph("Use these corrections with the compact result check for E001–E142 immediately before this insert.",st["b"]),Paragraph("E003 — Lift releases a package",st["h2"]),Paragraph("Solve y = 45.0 + 3.00t - 5.00t² = 0. Positive root t = (3 + √909)/10 = 3.315 s. Impact velocity = -30.15 m/s. Correct: 3.315 s; 30.15 m/s downward.",st["b"]),Paragraph("E005 — Stone released by a descending drone",st["h2"]),Paragraph("Solve y = 60.0 - 4.00t - 5.00t² = 0. Positive root t = (-4 + √1216)/10 = 3.087 s. Impact velocity = -34.87 m/s. Correct: 3.087 s; 34.87 m/s downward.",st["b"]),Paragraph("E007 — Package released from a rising balloon",st["h2"]),Paragraph("Solve 80.0 + 5.00t - 5.00t² = 0: t = (1 + √65)/2 = 4.531 s. Maximum height = 81.25 m. Impact speed = 40.31 m/s downward.",st["b"]),Paragraph("E090 — Angled force reduces normal force",st["h2"]),Paragraph("N = mg - F sin 30° = 15.0 N. Friction = 3.75 N. a = (50.0 cos 30° - 3.75)/4.00 = 9.8878 m/s². Correct to three significant figures: 9.89 m/s², not 9.91 m/s².",st["b"]),PageBreak(),Paragraph("Companion-bank wording and modelling corrections",st["h1"]),Paragraph("E063 — Moving walkway",st["h2"]),Paragraph("Correct the wording to say the person walks at 1.20 m/s relative to the walkway. The walkway moves at 0.80 m/s relative to the floor. Then floor speed is 2.00 m/s, walking time is 30.0 s and standing-still time is 75.0 s for a 60.0 m walkway.",st["b"]),Paragraph("E112 — Work against gravity and resistance",st["h2"]),Paragraph("Clarify that the ramp surface is frictionless and a separate resistive force of 20.0 N acts down the ramp. Then work values remain 300 J against gravity, 100 J against resistance and 400 J total.",st["b"]),Paragraph("Scope",st["h2"]),Paragraph("These six defects were found in the first answer-key scan. The remaining compact results have not all been independently verified. A result-only key is not a worked solution.",st["sm"])]
 SimpleDocTemplate(str(path),pagesize=A4,leftMargin=40*mm,rightMargin=40*mm,topMargin=25*mm,bottomMargin=23*mm,title="Mechanics Masterwork — Corrections").build(story)
def register(pdf,out):
 txt=out.parent/"_companion_extract.txt";run(["pdftotext","-layout",str(pdf),str(txt)])
 lines=txt.read_text(errors="replace").splitlines();rows=[]
 for i,line in enumerate(lines):
  m=re.match(r"\s*E(\d{3})\.\s*(.*?)\s+\[(\d)/5\]\s*$",line)
  if not m:continue
  block="\n".join(lines[i+1:i+12]);sm=re.search(r"SOURCE MAP:\s*(.+)",block,re.I);d=int(m.group(3))
  rows.append({"id":"E"+m.group(1),"title":m.group(2).strip(),"source_numeric_difficulty":d,"display_tier":{1:"★",2:"★★",3:"★★★",4:"★★★★★",5:"★★★★★"}[d],"source_map":sm.group(1).strip() if sm else "See source-map line in archive","status":"Included; compact answer check only; not final-approved"})
 txt.unlink(missing_ok=True)
 if len(rows)!=142:raise RuntimeError(f"Companion parser expected 142, got {len(rows)}")
 with out.open("w",newline="",encoding="utf-8-sig") as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 return rows
def extract_companion_problem_files(pdf,outdir,source_rows):
 outdir.mkdir(parents=True,exist_ok=True)
 # Remove only previously generated E### manuscripts so rerouting never leaves stale duplicates.
 for stale in outdir.rglob("E[0-9][0-9][0-9].md"):
  stale.unlink()
 for folder in sorted((p for p in outdir.rglob("*") if p.is_dir()),key=lambda p:len(p.parts),reverse=True):
  try:folder.rmdir()
  except OSError:pass
 txt=outdir/"_companion_parse.txt"
 run(["pdftotext","-layout",str(pdf),str(txt)])
 lines=txt.read_text(errors="replace").splitlines()
 starts=[]
 for i,line in enumerate(lines):
  m=re.match(r"\s*E(\d{3})\.\s*(.*?)\s+\[(\d)/5\]\s*$",line)
  if m:starts.append((i,m))
 if len(starts)!=142:raise RuntimeError(f"Expected 142 companion problem headings, found {len(starts)}")
 byid={str(q.get("id")):q for q in source_rows}
 def chapter_for(category):
  s=(category or "").lower()
  if "1d relative motion" in s:return "01_kinematics_1d"
  if any(x in s for x in ["2d/3d","vector","projectile","relative motion"]):return "02_vectors_and_2d_motion"
  if any(x in s for x in ["free fall","1d constant acceleration","average velocity","average speed","instantaneous velocity","instantaneous speed","average and instantaneous acceleration"]):return "01_kinematics_1d"
  if any(x in s for x in ["newton","pulley","friction"]):return "03_newtonian_dynamics"
  if any(x in s for x in ["circular motion","circular dynamics","gravitation"]):return "04_circular_motion_and_gravitation"
  if any(x in s for x in ["work","energy","power"]):return "05_work_energy_power"
  if any(x in s for x in ["momentum","impulse","systems of particles"]):return "06_momentum_and_systems"
  if "equilibrium" in s:return "07_equilibrium_extension"
  if any(x in s for x in ["rotation","rolling","torque"]):return "08_rotation_extension"
  return "99_review_required"
 index=[]
 for k,(line_idx,m) in enumerate(starts):
  end=starts[k+1][0] if k+1<len(starts) else len(lines)
  eid="E"+m.group(1);title=m.group(2).strip();level=int(m.group(3))
  source_map=""
  body=[]
  for raw in lines[line_idx+1:end]:
   q=raw.strip()
   if re.match(r"^(?:COMPACT\s+)?(?:ANSWER CHECK|ANSWERS|ANSWER KEY|QUICK ANSWERS|SOLUTIONS)\b",q,re.I):
    break
   if not q:body.append("");continue
   if q.upper().startswith("SOURCE MAP:"):
    source_map=q.split(":",1)[1].strip();continue
   if "FIVE-UNIT PHYSICS" in q or "MECHANICS MASTERWORK" in q or q.isdigit():continue
   body.append(q)
  while body and not body[-1]:body.pop()
  body_text="\n".join(body).strip()
  if len(body_text)<10:raise RuntimeError("Companion question "+eid+" body is empty or truncated")
  if not source_map:raise RuntimeError("Companion question "+eid+" is missing its source map")
  source_label=source_map.split("|",1)[0].strip().rsplit(" - ",1)[-1].strip()
  if re.fullmatch(r"Free-fall\s+\d+",source_label,re.I):
   source_id="FF-"+str(int(re.search(r"\d+",source_label).group())).zfill(2)
  else:
   source_id=source_label
  sr=byid.get(source_id)
  if sr is None:raise RuntimeError("Companion question "+eid+" source map "+repr(source_map)+" has no matching 142-bank ID")
  topic=sr.get("category","Unmapped")
  if not topic:raise RuntimeError("Source bank topic missing for "+source_id)
  stars={1:"★",2:"★★",3:"★★★",4:"★★★★★",5:"★★★★★"}[level]
  folder=outdir/chapter_for(topic);folder.mkdir(parents=True,exist_ok=True)
  target=folder/(eid+".md")
  content="# "+eid+" — "+title+"\n\n**Difficulty:** "+stars+"  \n**Source ID:** "+source_id+"  \n**Source map:** "+source_map+"  \n**Topic:** "+topic+"  \n**Editorial status:** Independently worded counterpart; compact answer check only; not final-approved.\n\n## Problem\n\n"+body_text+"\n"
  target.write_text(content,encoding="utf-8")
  index.append({"id":eid,"source_id":source_id,"title":title,"topic":topic,"chapter_directory":folder.name,"file":str(target.relative_to(outdir)),"difficulty":stars,"source_map":source_map,"solution_status":"COMPACT_ANSWER_ONLY"})

 txt.unlink(missing_ok=True)
 with (outdir/"INDEX.csv").open("w",newline="",encoding="utf-8-sig") as f:
  w=csv.DictWriter(f,fieldnames=list(index[0]));w.writeheader();w.writerows(index)
 (outdir.parent/"solutions").mkdir(parents=True,exist_ok=True)
 (outdir.parent/"solutions"/"README.md").write_text("# Worked solutions — E001–E142\\n\\nA compact answer check is not a worked solution. Every retained companion problem needs an independently derived solution that states the physical model, assumptions, frame, sign convention, governing law, derivation, numerical evaluation, units and physical check. Store one solution per stable E-ID. Do not mark a solution complete until it has been checked independently.\\n",encoding="utf-8")
 (outdir.parent/"solutions"/"SOLUTION_TEMPLATE.md").write_text("# E000 — [problem title]\\n\\n**Disposition:** PENDING  \\n**Independent verification:** PENDING  \\n**Source-solution comparison:** PENDING\\n\\n## Model and assumptions\\n\\n## Governing principle\\n\\n## Derivation\\n\\n## Numerical evaluation and units\\n\\n## Physical check\\n",encoding="utf-8")
 (outdir/"README.md").write_text("# 142 independently written companion problems\n\nEach item has an editable Markdown file with a stable E001–E142 ID, topic grouping, source map and provisional difficulty. These are independently worded counterparts; the source statements and source diagrams are not copied. The compact result check is in the companion PDF. Full independently checked worked solutions remain a separate requirement and must be added to solutions after review.\n",encoding="utf-8")
 return index

def split_pdf(reader,outdir):
 outdir.mkdir(parents=True,exist_ok=True);chunks=[]
 def emit(a,b):
  w=PdfWriter()
  for i in range(a,b):w.add_page(reader.pages[i])
  p=outdir/f"Mechanics_Masterwork_2027_PAGES_{a+1:03d}-{b:03d}.pdf"
  with p.open("wb") as f:w.write(f)
  if p.stat().st_size>=LIMIT:
   p.unlink()
   if b-a<=1:raise RuntimeError("Single PDF page exceeds 24.99 MiB")
   m=(a+b)//2;emit(a,m);emit(m,b)
  else:chunks.append(p)
 for a in range(0,len(reader.pages),80):emit(a,min(a+80,len(reader.pages)))
 return sorted(chunks,key=lambda p:int(re.search(r"PAGES_(\d+)-",p.name).group(1)))
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--source-root",type=Path,required=True);ap.add_argument("--repo-root",type=Path,default=Path(__file__).resolve().parents[1]);a=ap.parse_args()
 repo=a.repo_root.resolve();src=a.source_root.resolve();work=repo/"build/work";work.mkdir(parents=True,exist_ok=True)
 p1=src/"Mechanics_Masterwork_AI_Handoff_PART_1_of_2.zip";p2=src/"Mechanics_Masterwork_AI_Handoff_PART_2_of_2.zip"
 if not p1.exists() or not p2.exists():raise FileNotFoundError("Both source handoff ZIPs are required")
 x1=work/"extracted1";x2=work/"extracted2";unzip_checked(p1,x1);unzip_checked(p2,x2);h1=handoff_root(x1);h2=handoff_root(x2)
 dest=repo/"source_materials/handoff"
 for label,root in [("part1",h1),("part2",h2)]:
  out=dest/label
  if out.exists():shutil.rmtree(out)
  out.mkdir(parents=True)
  for dn in ["docs","reference_pdfs","split_archive","reference_assets"]:
   q=root/dn
   if not q.exists():continue
   if dn=="docs":
    (out/"docs").mkdir(parents=True,exist_ok=True)
    restricted=["twenty_extra_challenge_original_statements","twenty_extra_challenge_candidates_with_editorial_notes","ten_conceptual_questions_with_corrections"]
    for item in q.rglob("*"):
     if not item.is_file():continue
     if any(key in item.name.lower() for key in restricted):continue
     target=out/"docs"/item.relative_to(q);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(item,target)
    (out/"docs"/"RIGHTS_RESTRICTED_SOURCE_FILES.md").write_text("# Rights-restricted handoff items\n\nSome original third-party problem-statement collections are retained only inside the original user-supplied handoff ZIPs on main. Their loose extracted copies are not mirrored here until redistribution rights are confirmed. The source ZIP checksums and file inventory preserve traceability without reproducing original statements as separate public files.\n",encoding="utf-8")
   else:shutil.copytree(q,out/dn,dirs_exist_ok=True)
 inv=[]
 for label,z in [("part1",p1),("part2",p2)]:
  with zipfile.ZipFile(z) as f:
   for q in f.infolist():
    if not q.is_dir():inv.append({"part":label,"path":q.filename,"bytes":q.file_size,"compressed_bytes":q.compress_size})
 with (dest/"HANDOFF_FILE_INVENTORY.csv").open("w",newline="",encoding="utf-8-sig") as f:w=csv.DictWriter(f,fieldnames=list(inv[0]));w.writeheader();w.writerows(inv)
 # Quarantine supplied diagrams, never auto-insert.
 dz=src/"AI_Diagram_Package_Sorted.zip"
 if dz.exists():
  dx=work/"diagram_unpack";unzip_checked(dz,dx);out=repo/"assets/diagrams/source_quarantine"
  if out.exists():shutil.rmtree(out)
  out.mkdir(parents=True)
  for q in dx.rglob("*"):
   if q.is_file():
    z=out/q.relative_to(dx);z.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(q,z)
  shutil.copy2(dz,out/"AI_Diagram_Package_Sorted_SOURCE.zip")
  (repo/"assets/diagrams/README.md").write_text("# Diagram source quarantine\n\nThe supplied completion log records 91 tasks: 14 marked complete and 77 blocked. Each image remains quarantined until mapped to an exact question, checked geometrically and physically, inspected at print size and cleared for redistribution. Repository presence does not establish rights.\n",encoding="utf-8")
 segs=segments(h1,h2);archive=work/"Mechanics_Masterwork_283_PAGE_SOURCE_ARCHIVE.pdf";run(["pdfunite",*segs,str(archive)])
 ar=PdfReader(str(archive))
 if len(ar.pages)!=283:raise RuntimeError(f"Expected 283 archive pages, got {len(ar.pages)}")
 refs=list(h1.rglob("471_Masterwork_2027_Print_Edition.pdf"))
 if refs:
  d=repo/"reference_materials";d.mkdir(exist_ok=True);shutil.copy2(refs[0],d/refs[0].name)
 # Companion source range pages 260–278 in original.
 cw=PdfWriter()
 for i in range(259,278):
  cw.add_page(ar.pages[i])
  fit_page_to_a4(cw.pages[-1])
 raw=work/"companion_raw.pdf"
 with raw.open("wb") as f:cw.write(f)
 audit_summary={"KEEP":0,"IMPROVE":0,"RECONSTRUCT / BLOCKED":0,"REJECT":0,"PENDING":0}
 audit_csv=repo/"audits/QUESTION_CURATION_REGISTER.csv"
 if audit_csv.exists():
  for row in csv.DictReader(audit_csv.open(encoding="utf-8-sig")):
   key=row.get("Preliminary_Disposition","PENDING").strip().upper()
   if key in audit_summary:audit_summary[key]+=1
 audit_summary["total"]=sum(audit_summary.values())
 audit_summary["screened"]=audit_summary["total"]-audit_summary["PENDING"]
 fontpaths=setup_fonts();front=work/"frontmatter.pdf";err=work/"corrections.pdf";frontmatter(front,audit_summary);errata(err);er=PdfReader(str(err))
 cr=PdfWriter()
 for p in PdfReader(str(raw)).pages:cr.add_page(p)
 for p in er.pages:cr.add_page(p)
 rel=repo/"release";rel.mkdir(exist_ok=True)
 with (rel/"Mechanics_Masterwork_142_Companion_Set.pdf").open("wb") as f:cr.write(f)
 fr=PdfReader(str(front));mw=PdfWriter()
 for p in fr.pages:mw.add_page(p)
 for i,p in enumerate(ar.pages):
  mw.add_page(p)
  fit_page_to_a4(mw.pages[-1])
  if i==277:
   for e in er.pages:mw.add_page(e)
 mw.add_metadata({"/Title":"Mechanics Masterwork 2027 — Complete Working Edition","/Author":"Mechanics Masterwork project"})
 complete=work/"complete.pdf"
 with complete.open("wb") as f:mw.write(f)
 out_reader=PdfReader(str(complete))
 for page_number,page in enumerate(out_reader.pages,start=1):
  pw=float(page.mediabox.width);ph=float(page.mediabox.height)
  if abs(pw-float(A4[0]))>0.5 or abs(ph-float(A4[1]))>0.5:
   raise RuntimeError(f"Final page {page_number} is not A4: {pw} x {ph} pt")
 rows=register(complete,repo/"audits/COMPANION_142_REGISTER.csv")
 srcfiles=list(h1.rglob("human_authored_142_problem_bank.csv"))
 if srcfiles:
  data=list(csv.DictReader(srcfiles[0].open(encoding="utf-8-sig")))
  with (repo/"audits/RAW_SOURCE_142_METADATA.csv").open("w",newline="",encoding="utf-8-sig") as f:
   fields=["id","category","diagram_required","figure_markers","source","rights_status","disposition"];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
   for q in data:w.writerow({"id":q.get("id"),"category":q.get("category"),"diagram_required":q.get("diagram_required"),"figure_markers":q.get("figure_markers"),"source":q.get("source"),"rights_status":"Permission required for verbatim republication","disposition":"PENDING"})
 else:data=[]
 extracted=extract_companion_problem_files(raw,repo/"book/companion_problems",data)
 for old in rel.glob("Mechanics_Masterwork_2027_PAGES_*.pdf"):old.unlink()
 chunks=split_pdf(PdfReader(str(complete)),rel)
 (rel/"README.md").write_text("# Mechanics Masterwork — working release files\\n\\nThis directory contains the current complete working edition in numbered A4 page ranges. Join the files below in numeric order with `pdfunite` to recreate the full edition. Each part is below the 24.99 MB per-file limit.\\n\\n"+"".join(f"- {p.name} — {p.stat().st_size} bytes — SHA-256 `{digest(p)}`\\n" for p in chunks)+"\\nThe standalone companion problem volume is `Mechanics_Masterwork_142_Companion_Set.pdf`. This is a working edition, not a final or print-certified workbook; consult `../docs/audits/BUILD_AND_RELEASE_STATUS.md`.\\n",encoding="utf-8")
 m={"built_utc":datetime.now(timezone.utc).isoformat(),"status":"Complete working edition; not final or print-certified","archive_pages":len(ar.pages),"front_matter_pages":len(fr.pages),"correction_pages":len(er.pages),"combined_pages":len(mw.pages),"all_pages_a4":True,"companion_items":len(rows),"candidate_audit":audit_summary,"max_pdf_file_bytes":LIMIT,"fonts":fontpaths,"handoff_sha256":{"part1":digest(p1),"part2":digest(p2)},"source_archive_sha256":digest(archive),"pdf_parts":[{"file":p.name,"bytes":p.stat().st_size,"sha256":digest(p)} for p in chunks],"limitations":["All legacy questions and solutions are not independently audited.","The 142 companion problems currently have a compact answer key, not full worked solutions.",f"Only {audit_summary['screened']} of {audit_summary['total']} raw human-authored candidates have an initial editorial screen; {audit_summary['PENDING']} remain pending.","Diagram mapping and rights checks remain open.","The final curriculum and official-paper provenance audit remains open."]}
 (rel/"BUILD_MANIFEST.json").write_text(json.dumps(m,indent=2),encoding="utf-8")
 audit=repo/"docs/audits/BUILD_AND_RELEASE_STATUS.md";audit.parent.mkdir(parents=True,exist_ok=True)
 audit.write_text("# Build and release status\n\nBuilt UTC: "+m["built_utc"]+"\n\n- Source archive: 283 pages.\n- Front matter: "+str(len(fr.pages))+" pages.\n- Corrections: "+str(len(er.pages))+" pages.\n- Combined working edition: "+str(len(mw.pages))+" pages.\n- Companion problems parsed: "+str(len(rows))+" / 142.\n\nThis is a working edition, not a final or print-certified book. The inherited question banks, solutions, diagrams, provenance and full curriculum matrix remain under audit.\n\n## Split PDF files\n\n"+"".join(f"- {p.name}: {p.stat().st_size} bytes; SHA-256 {digest(p)}\n" for p in chunks)+"\n## Known limitations\n\n"+"".join(f"- {q}\n" for q in m["limitations"]),encoding="utf-8")
 files=[]
 for base in [repo/"book",repo/"docs",repo/"audits",repo/"assets",repo/"source_materials",repo/"reference_materials",repo/"release",repo/"scripts"]:
  if base.exists():
   for q in sorted(base.rglob("*")):
    if q.is_file():files.append({"path":str(q.relative_to(repo)),"bytes":q.stat().st_size,"sha256":digest(q)})
 with (repo/"SOURCE_FILE_MANIFEST.csv").open("w",newline="",encoding="utf-8-sig") as f:w=csv.DictWriter(f,fieldnames=["path","bytes","sha256"]);w.writeheader();w.writerows(files)
 print(json.dumps(m,indent=2));print("BUILD SUCCESS")
if __name__=="__main__":main()
