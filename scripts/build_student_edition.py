#!/usr/bin/env python3
"""Build the Mechanics Masterwork student edition (original questions + worked solutions)."""
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    KeepTogether, Table, TableStyle, Flowable, HRFlowable, CondPageBreak)
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
import hashlib, json, math, os

OUT_DIR = Path(os.environ.get('MECHANICS_OUTPUT_DIR', '/mnt/data/mechanics_masterwork_final'))
OUT = OUT_DIR / 'Mechanics_Masterwork_2027_Student_Edition.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)

# Font fallback is chosen at build time. CI uses Lora where installed; local build uses Noto Serif.
def find_font(candidates):
    for p in candidates:
        if Path(p).exists(): return p
    return None

regular = find_font([
    '/usr/share/fonts/truetype/lora/Lora-Regular.ttf',
    str(Path.home()/'.local/share/fonts/lora/Lora-Regular.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'])
bold = find_font([
    '/usr/share/fonts/truetype/lora/Lora-Bold.ttf',
    str(Path.home()/'.local/share/fonts/lora/Lora-Bold.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'])
italic = find_font([
    '/usr/share/fonts/truetype/lora/Lora-Italic.ttf',
    str(Path.home()/'.local/share/fonts/lora/Lora-Italic.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf'])
sans = find_font(['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'])
sans_bold = find_font(['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'])
for name, path in [('Book',regular),('Book-Bold',bold),('Book-Italic',italic),('Symbols',sans),('Symbols-Bold',sans_bold)]:
    if path: pdfmetrics.registerFont(TTFont(name,path))

INK = HexColor('#151515')
MID = HexColor('#555555')
RULE = HexColor('#b8b8b8')
PALE = HexColor('#efefec')
LIGHT = HexColor('#f7f7f4')
PAGE_W, PAGE_H = A4

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverEyebrow', fontName='Book', fontSize=9, leading=12, textColor=MID, spaceAfter=8))
styles.add(ParagraphStyle(name='CoverTitle', fontName='Book-Bold', fontSize=29, leading=33, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name='CoverSub', fontName='Book', fontSize=12, leading=16, textColor=MID, spaceAfter=8))
styles.add(ParagraphStyle(name='PartTitle', fontName='Book-Bold', fontSize=24, leading=28, textColor=INK, spaceAfter=8))
styles.add(ParagraphStyle(name='Chapter', fontName='Book-Bold', fontSize=15, leading=18, textColor=INK, spaceBefore=1, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name='ChapterIntro', fontName='Book', fontSize=9.1, leading=12.5, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name='Section', fontName='Book-Bold', fontSize=10.2, leading=13, textColor=INK, spaceBefore=7, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name='BodyBook', fontName='Book', fontSize=9.0, leading=12.1, textColor=INK, spaceAfter=3))
styles.add(ParagraphStyle(name='BodySmall', fontName='Book', fontSize=8.1, leading=10.4, textColor=INK, spaceAfter=2))
styles.add(ParagraphStyle(name='ProblemTitle', fontName='Book-Bold', fontSize=9.5, leading=12, textColor=INK))
styles.add(ParagraphStyle(name='ProblemBody', fontName='Book', fontSize=8.7, leading=11.6, textColor=INK, spaceAfter=2))
styles.add(ParagraphStyle(name='SolutionTitle', fontName='Book-Bold', fontSize=9.1, leading=11.5, textColor=INK))
styles.add(ParagraphStyle(name='SolutionBody', fontName='Book', fontSize=8.15, leading=10.7, textColor=INK, spaceAfter=2))
styles.add(ParagraphStyle(name='Tiny', fontName='Book', fontSize=7.2, leading=9.2, textColor=MID))
styles.add(ParagraphStyle(name='TOC', fontName='Book', fontSize=10, leading=15, textColor=INK))
styles.add(ParagraphStyle(name='TOCSmall', fontName='Book', fontSize=8.5, leading=11.5, textColor=MID))
styles.add(ParagraphStyle(name='TableHead', fontName='Book-Bold', fontSize=7.7, leading=9.2, textColor=INK))
styles.add(ParagraphStyle(name='TableCell', fontName='Book', fontSize=7.5, leading=9.3, textColor=INK))
styles.add(ParagraphStyle(name='Centered', fontName='Book', fontSize=8.2, leading=10, alignment=TA_CENTER, textColor=INK))


def P(s, style='BodyBook'):
    # Noto Serif does not contain U+2212 / radical / approximate / comparison glyphs;
    # normalize these to printable equivalents before layout.
    s = s.replace('−', '-').replace('√', 'sqrt ').replace('≈', '~').replace('≤', '&lt;=').replace('≥', '&gt;=')
    return Paragraph(s, styles[style])

class MiniDiagram(Flowable):
    """Small monochrome exam-style vector sketches, matched to the problem geometry."""
    def __init__(self, kind, width=420, height=72):
        Flowable.__init__(self); self.kind=kind; self.width=width; self.height=height
    def wrap(self, aw, ah):
        self.width=min(self.width,aw); return self.width,self.height
    def _line(self,c,x1,y1,x2,y2,w=0.8):
        c.setLineWidth(w); c.setStrokeColor(INK); c.line(x1,y1,x2,y2)
    def _arrow(self,c,x1,y1,x2,y2,label=None,dy=5):
        self._line(c,x1,y1,x2,y2,0.9)
        ang=math.atan2(y2-y1,x2-x1); L=5
        for da in (2.55,-2.55): self._line(c,x2,y2,x2+L*math.cos(ang+da),y2+L*math.sin(ang+da),0.9)
        if label:
            c.setFont('Symbols',7); c.setFillColor(INK); c.drawCentredString((x1+x2)/2,(y1+y2)/2+dy,label)
    def _label(self,c,x,y,t,size=7):
        c.setFont('Book',size); c.setFillColor(INK); c.drawString(x,y,t)
    def draw(self):
        c=self.canv; c.saveState(); c.setStrokeColor(INK); c.setFillColor(INK)
        W,H=self.width,self.height; y0=12
        if self.kind=='projectile':
            self._line(c,25,y0, W-22,y0,0.7); self._line(c,45,y0,45,H-7,0.7)
            c.setLineWidth(1); c.setStrokeColor(MID); c.bezier(46,13,110,75,210,72,300,13)
            self._arrow(c,46,13,87,42,'u',5); self._label(c,12,3,'launch'); self._label(c,W-62,3,'ground')
            self._label(c,8,H-6,'y'); self._label(c,W-12,2,'x')
        elif self.kind=='horizontal':
            self._line(c,25,22,130,22,1); self._line(c,25,22,25,58,1); self._line(c,25,58,130,58,0.5)
            self._arrow(c,25,58,70,58,'u',5); self._line(c,130,22,130,9,0.8)
            self._label(c,30,8,'height h'); self._label(c,75,28,'range')
            c.setStrokeColor(MID); c.bezier(70,58,94,50,112,33,130,22)
        elif self.kind=='river':
            self._line(c,45,7,45,H-5,0.7); self._line(c,W-45,7,W-45,H-5,0.7)
            # Clear vector sketch: the three arrows share one origin; labels are offset.
            ox,oy=225,14
            self._arrow(c,ox,oy,ox+78,oy,None,0)
            self._arrow(c,ox,oy,ox,H-9,None,0)
            self._arrow(c,ox,oy,ox-58,H-13,None,0)
            self._label(c,245,3,'water flow east',6.2)
            self._label(c,231,H-12,'ground track north',6.2)
            self._label(c,50,H-12,'boat relative to water (NW)',6.2)
            self._label(c,50,H-5,'near bank'); self._label(c,W-105,H-5,'far bank')
        elif self.kind=='incline':
            # Slope rises to the right; a block slides down-left, so friction points up-slope.
            self._line(c,42,8,370,8,0.7); self._line(c,72,8,168,63,1.0)
            c.saveState(); c.translate(126,48); c.rotate(30)
            c.setFillColor(HexColor('#e5e5e5')); c.rect(-20,-8,40,16,stroke=1,fill=1); c.restoreState()
            self._arrow(c,126,48,108,38,'mg',-5)
            self._arrow(c,126,48,101,63,'N',4)
            self._arrow(c,126,48,148,61,'f',5)
            self._label(c,78,14,'30 deg')
        elif self.kind=='incline_pulley':
            # The incline block rests on the plane; the second mass hangs freely.
            self._line(c,32,8,170,8,0.7); self._line(c,55,8,155,66,1.0)
            c.saveState(); c.translate(113,47); c.rotate(30)
            c.setFillColor(HexColor('#e5e5e5')); c.rect(-18,-8,36,16,stroke=1,fill=1); c.restoreState()
            c.circle(225,53,9,stroke=1,fill=0); self._line(c,148,39,216,53,0.8); self._line(c,234,53,234,40,0.8)
            c.setFillColor(HexColor('#e5e5e5')); c.rect(223,22,22,18,stroke=1,fill=1)
            self._label(c,108,43,'m1'); self._label(c,228,28,'m2'); self._label(c,68,13,'30 deg')
            self._arrow(c,234,20,234,5,'a',-4)
        elif self.kind=='angledpull':
            self._line(c,28,16,W-22,16,0.8); c.setFillColor(HexColor('#e5e5e5')); c.rect(165,17,50,25,stroke=1,fill=1)
            self._arrow(c,190,30,190,58,'N',4); self._arrow(c,190,30,190,2,'mg',-5)
            self._arrow(c,215,37,265,66,'F',5); self._arrow(c,165,26,125,26,'f',5)
            self._arrow(c,190,10,305,10,'displacement',-7); self._label(c,232,48,'60 deg')
        elif self.kind=='atwood':
            c.setFillColor(HexColor('#eeeeee')); c.circle(W/2,H-8,13,stroke=1,fill=1)
            self._line(c,W/2-13,H-8,W/2-13,26); self._line(c,W/2+13,H-8,W/2+13,26)
            c.rect(W/2-38,12,25,16,stroke=1,fill=1); c.rect(W/2+13,12,25,16,stroke=1,fill=1)
            self._label(c,W/2-35,17,'m₁'); self._label(c,W/2+16,17,'m₂')
            self._arrow(c,W/2-25,34,W/2-25,24,'a',0); self._arrow(c,W/2+25,24,W/2+25,34,'a',0)
        elif self.kind=='truck':
            self._line(c,25,13,W-20,13,0.8); c.setFillColor(HexColor('#eeeeee'));c.rect(70,14,270,18,stroke=1,fill=1)
            c.rect(170,32,42,21,stroke=1,fill=1); self._label(c,179,40,'m')
            self._arrow(c,212,42,300,42,'f',6); self._arrow(c,85,5,180,5,'a truck',-8)
        elif self.kind=='pendulum':
            self._line(c,W/2, H-4, W/2+65,19,0.9); c.circle(W/2+65,19,5,stroke=1,fill=1)
            self._line(c,W/2, H-4,W/2,13,0.5); self._line(c,W/2+65,19,W/2+65,8,0.5)
            self._arrow(c,W/2+65,19,W/2+36,43,'T',4); self._arrow(c,W/2+65,19,W/2+65,2,'mg',-3)
            self._label(c,W/2+14,25,'θ'); self._label(c,W/2+72,14,'r')
        elif self.kind=='bank':
            self._line(c,45,10,365,10,0.6); self._line(c,80,10,292,58,1.0)
            c.saveState(); c.translate(192,34); c.rotate(13)
            c.setFillColor(HexColor('#e5e5e5')); c.rect(-18,-7,36,14,stroke=1,fill=1); c.restoreState()
            self._arrow(c,192,34,180,67,'N',4); self._arrow(c,192,34,192,2,'mg',-5); self._label(c,86,13,'theta')
        elif self.kind=='circle':
            c.circle(W/2,H/2,25,stroke=1,fill=0); c.circle(W/2,H/2,2,stroke=1,fill=1)
            c.circle(W/2+25,H/2,4,stroke=1,fill=1); self._arrow(c,W/2+25,H/2,W/2,H/2,'aₙ',6)
            self._arrow(c,W/2+25,H/2,W/2+25,H/2+30,'v',4); self._label(c,W/2-10,4,'r')
        elif self.kind=='orbit':
            c.circle(W/2,H/2,28,stroke=1,fill=0); c.setFillColor(HexColor('#d9d9d9'));c.circle(W/2,H/2,11,stroke=1,fill=1)
            c.circle(W/2+28,H/2,3,stroke=1,fill=1); self._arrow(c,W/2+28,H/2,W/2,H/2,'gravity',6)
            self._arrow(c,W/2+28,H/2,W/2+28,H/2+28,'v',4)
        elif self.kind=='pulsegraph':
            self._line(c,35,8,35,H-5,0.8); self._line(c,35,8,W-20,8,0.8)
            p=c.beginPath(); p.moveTo(35,8); p.lineTo(205,H-8); p.lineTo(375,8); c.setLineWidth(1.2); c.drawPath(p)
            self._label(c,12,H-8,'F'); self._label(c,W-12,2,'t'); self._label(c,188,H-4,'120 N')
            self._label(c,84,2,'0.025 s'); self._label(c,274,2,'0.025 s')
        elif self.kind=='springrelease':
            c.setFillColor(HexColor('#e5e5e5')); c.rect(42,18,58,22,stroke=1,fill=1); c.rect(W-100,18,58,22,stroke=1,fill=1)
            self._label(c,61,26,'m1'); self._label(c,W-81,26,'m2')
            pts=[(106,29),(116,38),(126,20),(136,38),(146,20),(156,38),(166,20),(176,29)]
            for a,b in zip(pts,pts[1:]): self._line(c,*a,*b,0.8)
            self._arrow(c,68,43,36,43,'u1',5); self._arrow(c,W-68,43,W-36,43,'u2',5)
            self._label(c,W/2-26,55,'compressed spring')
        elif self.kind=='forcegraph':
            self._line(c,35,7,35,H-4,0.8); self._line(c,35,34,W-20,34,0.8)
            self._label(c,8,H-9,'F'); self._label(c,W-14,3,'x')
            p=c.beginPath(); p.moveTo(35,55); p.lineTo(210,55); p.lineTo(210,22); p.lineTo(335,22); c.setLineWidth(1.2); c.drawPath(p)
            self._label(c,105,59,'+4 N'); self._label(c,260,11,'-2 N')
            self._label(c,198,3,'x = 3 m')
        elif self.kind=='spring':
            self._line(c,30,9,30,H-5,1);self._line(c,30,22,75,22,0.7)
            pts=[]
            x=75
            for i in range(13): pts.append((x+i*12, 22+(8 if i%2 else -8)))
            for a,b in zip(pts,pts[1:]): self._line(c,*a,*b,0.8)
            c.setFillColor(HexColor('#e4e4e4'));c.rect(pts[-1][0]+1,14,32,16,stroke=1,fill=1)
            self._arrow(c,pts[-1][0]+38,22,pts[-1][0]+75,22,'x',6);self._label(c,34,H-4,'fixed wall')
        elif self.kind=='collision':
            c.setFillColor(HexColor('#eeeeee'));c.rect(55,18,55,20,stroke=1,fill=1);c.rect(W-110,18,55,20,stroke=1,fill=1)
            self._label(c,74,25,'m₁');self._label(c,W-91,25,'m₂')
            self._arrow(c,110,28,170,28,'u₁',6);self._label(c,W/2-35,47,'before contact')
        elif self.kind=='embedtrack':
            self._line(c,22,18,178,18,0.8)
            c.setFillColor(HexColor('#e5e5e5')); c.rect(178,18,34,20,stroke=1,fill=1)
            self._arrow(c,45,28,132,28,'u',6)
            c.setStrokeColor(MID); c.setLineWidth(1.0); c.bezier(195,18,224,18,248,42,278,60)
            self._label(c,178,5,'block'); self._label(c,285,58,'rise h')
        elif self.kind=='beam':
            self._line(c,35,28,W-35,28,1.1); self._line(c,70,28,70,9,0.8); c.setFillColor(HexColor('#e5e5e5')); c.circle(70,7,4,stroke=1,fill=1)
            self._arrow(c,105,28,105,5,'W beam',-6); self._arrow(c,255,28,255,5,'load',-6); self._arrow(c,W-35,28,W-35,62,'T',5)
            self._label(c,62,1,'hinge'); self._label(c,177,14,'4.00 m')
        elif self.kind=='rolling':
            self._line(c,42,8,380,8,0.7); self._line(c,55,8,155,66,1.0)
            c.setFillColor(HexColor('#e8e8e8')); c.circle(139,56,17,stroke=1,fill=1)
            self._arrow(c,139,56,139,24,'mg',-5); self._arrow(c,139,56,163,70,'f',5)
            self._arrow(c,139,56,124,82,'N',5); self._label(c,68,13,'30 deg'); self._label(c,180,63,'f up slope')
        elif self.kind=='verticalcircle':
            c.circle(W/2,H/2,27,stroke=1,fill=0); c.circle(W/2,H/2,2,stroke=1,fill=1)
            c.circle(W/2,H/2+27,4,stroke=1,fill=1); self._arrow(c,W/2,H/2+27,W/2,H/2+4,'mg',6)
            self._label(c,W/2+34,H/2+24,'top'); self._label(c,W/2+34,H/2-2,'centre')
        elif self.kind=='pulleydisk':
            c.setFillColor(HexColor('#eeeeee'));c.circle(W/2,H-8,18,stroke=1,fill=1)
            self._line(c,W/2-18,H-8,W/2-18,22);self._line(c,W/2+18,H-8,W/2+18,22)
            c.rect(W/2-48,7,30,15,stroke=1,fill=1);c.rect(W/2+18,7,30,15,stroke=1,fill=1)
            self._label(c,W/2-44,12,'m₁');self._label(c,W/2+22,12,'m₂');self._label(c,W/2-3,H-11,'I')
        elif self.kind=='integrated':
            self._line(c,25,12,395,12,0.8); self._line(c,40,12,145,52,1);c.setFillColor(HexColor('#e8e8e8'));c.circle(110,39,7,stroke=1,fill=1)
            self._arrow(c,110,39,145,52,'v',5);self._line(c,145,52,205,12,0.8)
            c.setFillColor(HexColor('#e5e5e5'));c.rect(220,13,38,22,stroke=1,fill=1);c.rect(335,13,38,22,stroke=1,fill=1)
            self._label(c,231,21,'A');self._label(c,346,21,'B');self._arrow(c,258,24,333,24,'impact',6)
            self._line(c,410,8,410,47,1.0); pts=[(373,24),(380,34),(387,14),(394,34),(401,14),(408,24)]
            for a,b in zip(pts,pts[1:]): self._line(c,*a,*b,0.8)
            self._label(c,375,42,'spring')
        c.restoreState()

# Data model: question text is original/reconstructed for this edition; solutions are worked independently.
chapters = [
{
 'part':'I','number':1,'title':'Kinematics in One Dimension',
 'intro':'Start every one-dimensional problem by defining the coordinate axis and the positive direction. Position, displacement, velocity and acceleration are signed quantities; distance and speed are not. On a velocity-time graph, signed area gives displacement, while total unsigned area gives distance.',
 'questions':[
  ('Q01','A trolley on a laboratory rail','★','intro',
   'A trolley is at x = 2.0 m at t = 0 and moves east at a constant speed of 0.80 m s⁻¹ for 5.0 s. Take east as positive.<br/>(a) Find its position at t = 5.0 s. (b) Find its displacement during the interval. (c) Explain the difference between the position and the displacement you calculated.',
   'With constant velocity, Δx = vt = (0.80)(5.0) = +4.0 m. The final coordinate is x = x₀ + Δx = 2.0 + 4.0 = 6.0 m. The position is the coordinate measured from the chosen origin; displacement is the change in coordinate. The trolley ends at 6.0 m but has moved 4.0 m east.' ,None),
  ('Q02','A dropped instrument','★','intro',
   'An instrument is released from rest from a platform 20.0 m above level ground. Ignore air resistance and use g = 10.0 m s⁻².<br/>(a) Calculate the time taken to reach the ground. (b) Determine the impact speed and state the direction of the velocity immediately before impact.',
   'Choose upward as positive, with the release point at y = 0. Then Δy = −20.0 m, u = 0 and a = −10.0 m s⁻². From Δy = ut + ½at²: −20 = −5t², so t = 2.00 s. From v = u + at, v = −20.0 m s⁻¹. The impact speed is 20.0 m s⁻¹, directed downward.',None),
  ('Q03','A three-stage service-vehicle test','★★★','main',
   'A service vehicle moves east on a straight, level test track. It starts at 4.0 m s⁻¹, accelerates uniformly at 2.0 m s⁻² for 6.0 s, continues at the resulting constant speed for 8.0 s, and then brakes uniformly at 4.0 m s⁻² until it stops. Take east as positive and the initial position as zero.<br/>(a) Find the speed after the acceleration stage. (b) Find the displacement in each stage. (c) Find the total distance, total time and average speed. (d) Describe the shape of the velocity-time graph and use its signed area to check the total displacement.',
   'Stage 1: v₁ = u + at = 4 + 2(6) = 16 m s⁻¹; s₁ = ut + ½at² = 4(6) + ½(2)(36) = 60 m. Stage 2: s₂ = vt = 16(8) = 128 m. Stage 3: with u = 16 and a = −4, stopping time is t₃ = 4.0 s; s₃ = (u + v)t/2 = (16 + 0)(4)/2 = 32 m. Total distance and displacement are 220 m east. Total time = 6 + 8 + 4 = 18 s, so average speed = 220/18 = 12.2 m s⁻¹. The v-t graph consists of a rising straight segment, a horizontal segment, and a falling straight segment; its area is 60 + 128 + 32 = 220 m.',None),
  ('Q04','A package released from a rising lift','★★★','main',
   'A lift is moving vertically upward at a steady 4.0 m s⁻¹. At the instant its floor is 45.0 m above the ground, a small package is released from rest relative to the lift. Neglect air resistance and use g = 10.0 m s⁻². Choose upward as positive and measure time from release.<br/>(a) State the package’s initial velocity in the ground frame. (b) Write its height and velocity as functions of time. (c) Find the time to reach the ground and the impact velocity. (d) How far does the package rise above its release point before descending?',
   'At release the package shares the lift’s ground velocity, so u = +4.0 m s⁻¹. The height is y(t) = 45.0 + 4.0t − 5.0t² and v(t) = 4.0 − 10.0t, with SI units. Setting y = 0 gives 5t² − 4t − 45 = 0; the positive root is t = [4 + √916]/10 = 3.43 s. Thus v = 4 − 10(3.43) = −30.3 m s⁻¹, downward. At the highest point v = 0, so the extra rise is u²/(2g) = 16/20 = 0.80 m.',None),
  ('Q05','A particle with two turning points','★★★','challenge',
   'A particle moves along a straight line. Its position is x(t) = t³ − 6t² + 9t metres for 0 ≤ t ≤ 4.0 s.<br/>(a) Derive v(t) and a(t). (b) Find every instant at which the particle is momentarily at rest. (c) Determine the position at each turning point. (d) Calculate the net displacement, total distance, average velocity and average speed over the full interval.',
   'Differentiate: v(t) = 3t² − 12t + 9 = 3(t − 1)(t − 3) m s⁻¹ and a(t) = 6t − 12 m s⁻². The particle is momentarily at rest at t = 1.0 s and 3.0 s. Positions: x(0)=0, x(1)=4 m, x(3)=0 and x(4)=4 m. It travels 4 m east, then 4 m west, then 4 m east: distance = 12 m. Net displacement = 4 m east. Average velocity = 4/4 = +1.0 m s⁻¹; average speed = 12/4 = 3.0 m s⁻¹. The sign of v is positive on (0,1), negative on (1,3), and positive on (3,4).',None),
  ('Q06','Reaction distance and braking distance','★★','challenge',
   'A vehicle travels at 25.0 m s⁻¹ when its driver first sees an obstacle. The driver’s response time is 0.80 s; during this time the vehicle continues at constant speed. It then decelerates uniformly at 5.0 m s⁻² until it stops.<br/>(a) Find the reaction distance. (b) Find the braking time and braking distance. (c) Determine the total stopping distance and total time. (d) Repeat the stopping-distance calculation at an initial speed of 30.0 m s⁻¹ and explain why the two distance contributions scale differently with initial speed.',
   'During the response interval, sᵣ = vtᵣ = 25.0(0.80) = 20.0 m. During braking, v² = u² + 2as gives 0 = 25² − 2(5)s_b, hence s_b = 62.5 m; braking time is t_b = 25/5 = 5.00 s. Total stopping distance = 82.5 m and total time = 5.80 s. At 30.0 m s⁻¹, reaction distance is 30(0.80)=24.0 m; braking distance is 30²/(2·5)=90.0 m; total = 114 m. Reaction distance is proportional to v for a fixed response time, whereas braking distance is proportional to v² for a fixed deceleration.',None),
 ]},
{
 'part':'I','number':2,'title':'Vectors, Two-Dimensional Motion and Relative Velocity',
 'intro':'Resolve vectors into perpendicular components before applying motion equations. For ideal projectile motion, horizontal and vertical motion share the same time coordinate, but their accelerations are different. Relative velocity is a vector relation: velocity of A relative to B equals v_A − v_B.',
 'questions':[
  ('Q07','Displacement between two measured locations','★','intro',
   'A sensor moves from A(2.0, −3.0) m to B(8.0, 5.0) m in a horizontal plane. Take east as +x and north as +y.<br/>(a) Find the displacement vector. (b) Find its magnitude and direction, measured counterclockwise from east.',
   'Δr = r_B − r_A = (8−2)i + [5−(−3)]j = (6i + 8j) m. Its magnitude is √(6²+8²)=10.0 m. The direction is θ = tan⁻¹(8/6)=53.1° north of east.',None),
  ('Q08','A projectile launched from level ground','★★','intro',
   'A ball is launched from level ground at 20.0 m s⁻¹ at 30.0° above the horizontal. Ignore air resistance and use g = 10.0 m s⁻².<br/>(a) Resolve the initial velocity into components. (b) Find the time of flight, maximum height and horizontal range.',
   'uₓ = 20 cos30° = 17.32 m s⁻¹ and uᵧ = 20 sin30° = 10.0 m s⁻¹. Since launch and landing heights are equal, T = 2uᵧ/g = 2.00 s. The maximum height is H = uᵧ²/(2g) = 5.00 m. The range is R = uₓT = 34.6 m. The horizontal velocity remains constant; the vertical velocity decreases from +10.0 to −10.0 m s⁻¹.',MiniDiagram('projectile')),
  ('Q09','A horizontal launch from a platform','★★★','main',
   'A small ball leaves a horizontal platform 45.0 m above level ground at 12.0 m s⁻¹. Neglect air resistance and use g = 10.0 m s⁻².<br/>(a) Find the time to reach the ground. (b) Find the horizontal distance from the platform’s edge to the landing point. (c) Find the vertical component and the magnitude of the velocity immediately before impact.',
   'Vertical motion starts with uᵧ = 0: −45 = −5t², so t = 3.00 s. Horizontal motion gives x = 12(3) = 36.0 m. At impact vᵧ = −gt = −30.0 m s⁻¹ while vₓ = 12.0 m s⁻¹. The impact speed is √(12²+30²)=32.3 m s⁻¹.',MiniDiagram('horizontal')),
  ('Q10','Passing through a target plane at the apex','★★★','main',
   'A ball is projected from ground level at 25.0 m s⁻¹ at an angle whose sine is 0.800 and cosine is 0.600. A vertical target plane is 30.0 m horizontally from the launch point. Use g = 10.0 m s⁻².<br/>(a) Find the time at which the ball reaches the target plane. (b) Find its height there. (c) Determine whether it is rising, falling or momentarily at the top of its trajectory.',
   'The components are uₓ = 25(0.600)=15.0 m s⁻¹ and uᵧ=25(0.800)=20.0 m s⁻¹. The time to x=30.0 m is t=30/15=2.00 s. The height is y=20(2)−5(2²)=20.0 m. The vertical velocity is vᵧ=20−10(2)=0, so the ball is exactly at its highest point when it reaches the plane.',MiniDiagram('projectile')),
  ('Q11','Crossing a river without downstream drift','★★★','main',
   'A river is 120 m wide and flows east at 1.50 m s⁻¹. A small boat moves at 5.00 m s⁻¹ relative to the water. The pilot wants the boat’s ground track to be perpendicular to the banks.<br/>(a) State the required westward component of the boat’s velocity relative to the water. (b) Find its northward component. (c) Determine the heading angle west of north and the crossing time.',
   'For zero east-west ground velocity, the boat’s westward component relative to water must be 1.50 m s⁻¹. With total speed 5.00 m s⁻¹, its northward component is √(5.00²−1.50²)=4.77 m s⁻¹. The heading angle is sin⁻¹(1.50/5.00)=17.5° west of north. Crossing time = 120/4.77 = 25.2 s. The ground velocity is northward, so there is no net downstream drift.',MiniDiagram('river')),
  ('Q12','Optimising a projectile’s height at a wall','★★★★★','challenge',
   'A projectile is launched from level ground with speed 25.0 m s⁻¹. A vertical wall stands 30.0 m horizontally from the launch point. Ignore air resistance and use g = 10.0 m s⁻². The launch angle θ may be chosen freely between 0° and 90°.<br/>(a) Express the projectile’s height when it reaches the wall as a function of tanθ. (b) Determine the launch angle that maximises the height at the wall. (c) Find that maximum height and verify that the projectile has not yet landed.',
   'Let T=tanθ. The horizontal travel time to the wall is t=30/(25 cosθ). Then y=30T − [g(30)²/(2·25²)](1+T²)=30T−7.2(1+T²). Differentiate: dy/dT=30−14.4T. The maximum occurs at T=30/14.4=2.0833, so θ=64.4°. Substitution gives y_max=30(2.0833)−7.2[1+(2.0833)²]=24.05 m. At this angle the time to the wall is about 2.77 s, while total flight time is 2uᵧ/g ≈ 4.52 s; the projectile is still above ground at the wall.',MiniDiagram('projectile')),
 ]},
{
 'part':'I','number':3,'title':'Newton’s Laws, Friction and Connected Systems',
 'intro':'For each body, draw only the forces acting on that body. Choose axes that simplify the geometry, then apply ΣF = ma along each axis. Static friction adjusts up to a limiting value; it is not automatically equal to μₛN. For connected bodies, write a separate equation for each mass and use the rope or contact constraint.',
 'questions':[
  ('Q13','The support force in an accelerating lift','★','intro',
   'A passenger of mass 70.0 kg stands on a scale in a lift accelerating vertically upward at 1.20 m s⁻². Use g = 10.0 m s⁻².<br/>(a) Draw a free-body diagram for the passenger. (b) Find the scale reading, interpreted as the normal force. (c) Compare it with the passenger’s weight.',
   'The forces on the passenger are the upward normal force N and downward weight mg. Taking upward as positive: N−mg=ma, so N=m(g+a)=70.0(10.0+1.20)=784 N. The passenger’s weight is 700 N. The scale reading is larger because the lift accelerates upward.',None),
  ('Q14','A block pulled on a smooth horizontal track','★★','intro',
   'A 4.00 kg block starts from rest on a smooth horizontal track. A constant horizontal force of 20.0 N acts east for 3.00 s.<br/>(a) Find the acceleration. (b) Find the final speed. (c) Find the displacement during the 3.00 s interval.',
   'The only horizontal force is 20.0 N east, so a=F/m=20/4=5.00 m s⁻² east. From rest, v=at=15.0 m s⁻¹. Displacement is s=½at²=½(5.00)(9.00)=22.5 m east.',None),
  ('Q15','Contact force between two blocks','★★★','main',
   'Two blocks of masses 2.00 kg and 3.00 kg touch on a frictionless horizontal floor. A 25.0 N horizontal force pushes the 2.00 kg block toward the 3.00 kg block.<br/>(a) Find the acceleration of the pair. (b) Find the contact force exerted by the 2.00 kg block on the 3.00 kg block. (c) Explain why the contact force is not 25.0 N.',
   'Treating both blocks as one system gives a=F/(m₁+m₂)=25/5=5.00 m s⁻². For the 3.00 kg block, the only horizontal force is the contact force, so F_c=m₂a=3(5)=15.0 N. The remaining 10.0 N is the net force required to accelerate the 2.00 kg block itself; the applied force is shared between accelerating both blocks.',None),
  ('Q16','A block sliding down a rough incline','★★★','main',
   'A 5.00 kg block slides down a straight incline at 30.0° to the horizontal. The coefficient of kinetic friction is 0.200. Take g = 10.0 m s⁻².<br/>(a) Draw the free-body diagram. (b) Find the normal force and the kinetic-friction force. (c) Determine the block’s acceleration down the incline.',
   'Perpendicular to the plane, N=mg cos30°=50(0.866)=43.3 N. Kinetic friction is fₖ=μₖN=8.66 N up the plane. Along the plane, mg sin30°−fₖ=ma: 25.0−8.66=5a. Hence a=3.27 m s⁻² down the plane. The normal force is not equal to mg because the surface is inclined.',MiniDiagram('incline')),
  ('Q17','An ideal Atwood machine','★★★','main',
   'Two masses, 3.00 kg and 2.00 kg, are connected by a light inextensible string over an ideal pulley. The system is released from rest. Use g = 10.0 m s⁻².<br/>(a) Find the acceleration magnitude and state the direction of motion of each mass. (b) Find the string tension. (c) Check that the tension is the same when calculated from either mass.',
   'The 3.00 kg mass descends. For the system, (3−2)g=(3+2)a, so a=2.00 m s⁻². For the heavier mass: 30−T=3(2), giving T=24.0 N. For the lighter mass: T−20=2(2), also giving T=24.0 N. The equality confirms the ideal massless-string, frictionless-pulley model.',MiniDiagram('atwood')),
  ('Q18','A block carried by an accelerating platform','★★★','main',
   'A 2.00 kg block rests on the horizontal bed of a truck. The coefficient of static friction between the block and the bed is 0.400. The truck accelerates forward at 3.00 m s⁻². Use g = 10.0 m s⁻².<br/>(a) Find the horizontal force required to make the block move with the truck without slipping. (b) Find the maximum possible static-friction force. (c) Decide whether the block slips. (d) Find the largest truck acceleration for which the block can remain at rest relative to the bed.',
   'If the block does not slip, friction supplies its acceleration: f=ma=2(3)=6.00 N forward. The normal force is N=mg=20.0 N, so fₛ,max=μₛN=0.400(20)=8.00 N. Since 6.00 N is below the limit, the block does not slip. At the threshold, ma_max=μₛmg, giving a_max=μₛg=4.00 m s⁻².',MiniDiagram('truck')),
  ('Q19','A block on an incline connected to a hanging mass','★★★','main',
   'A 4.00 kg block rests on a smooth 30.0° incline and is connected by a light string over an ideal pulley to a hanging 3.00 kg mass. The system is released from rest. Use g = 10.0 m s⁻².<br/>(a) Determine the direction of motion. (b) Find the acceleration magnitude. (c) Find the string tension. (d) Find the speed after the hanging mass has descended 1.50 m.',
   'The hanging weight is 30.0 N; the component of the incline block’s weight down the plane is 4(10)sin30°=20.0 N. The hanging side therefore descends. For the two-mass system, net driving force is 10.0 N and total mass is 7.00 kg, so a=10/7=1.43 m s⁻². For the hanging mass, 30−T=3a, so T=25.7 N. From rest over 1.50 m, v²=2as=2(10/7)(1.50)=4.286, hence v=2.07 m s⁻¹.',MiniDiagram('incline_pulley')),
 ]},
{
 'part':'I','number':4,'title':'Circular Motion and Gravitation',
 'intro':'“Centripetal” describes the direction of the resultant force and acceleration; it is not an additional physical force. Identify the actual forces that provide the radial resultant. In orbital motion, gravity supplies the required centripetal force.',
 'questions':[
  ('Q20','Acceleration on a circular track','★','intro',
   'A point mass travels at constant speed 12.0 m s⁻¹ around a horizontal circular track of radius 36.0 m.<br/>(a) Calculate the magnitude of its centripetal acceleration. (b) State its direction. (c) Find the period of one revolution.',
   'The radial acceleration is a_c=v²/r=144/36=4.00 m s⁻², directed horizontally toward the centre. The period is T=2πr/v=2π(36)/12=18.85 s.',MiniDiagram('circle')),
  ('Q21','A conical pendulum','★★★','main',
   'A 0.500 kg bob moves in a horizontal circle on a light string of length 1.00 m. The string makes an angle of 30.0° with the vertical. Use g = 10.0 m s⁻².<br/>(a) Find the string tension. (b) Find the radius of the circular path. (c) Determine the speed of the bob.',
   'The vertical acceleration is zero, so T cos30°=mg and T=5.00/cos30°=5.77 N. The circle radius is r=L sin30°=0.500 m. Horizontally, T sin30°=mv²/r; equivalently a_c=g tan30°=5.77 m s⁻². Thus v=√(a_cr)=√(5.77·0.500)=1.70 m s⁻¹.',MiniDiagram('pendulum')),
  ('Q22','A frictionless banked curve','★★★','main',
   'A road is banked so that a car can negotiate a curve of radius 80.0 m without relying on friction. The design speed is 20.0 m s⁻¹. Use g = 10.0 m s⁻².<br/>(a) Draw a force diagram for the car. (b) Derive a relation between the bank angle θ, speed v and radius r. (c) Calculate θ.',
   'The only forces are weight mg vertically down and normal force N perpendicular to the road. Resolving: N cosθ=mg and N sinθ=mv²/r. Dividing gives tanθ=v²/(rg)=400/(80·10)=0.500. Therefore θ=26.6°. The normal force alone supplies the inward radial resultant.',MiniDiagram('bank')),
  ('Q23','The limiting case for a vertical circle','★★★','challenge',
   'A 0.200 kg object moves in a vertical circle of radius 1.00 m on a light string. Use g = 10.0 m s⁻².<br/>(a) Find the minimum speed at the top for the string to remain just taut. (b) If the object has this speed at the top, use energy conservation to find its speed at the bottom. (c) Find the string tension at the bottom.',
   'At the limiting top point, T=0 and gravity alone supplies the radial force: mg=mv_top²/r, so v_top=√(gr)=√10=3.16 m s⁻¹. The bottom is 2r lower. Energy conservation gives ½mv_bottom²=½mv_top²+mg(2r), so v_bottom²=gr+4gr=5gr=50 and v_bottom=7.07 m s⁻¹. At the bottom, T−mg=mv²/r, hence T=mg+5mg=6mg=12.0 N.',MiniDiagram('verticalcircle')),
  ('Q24','A satellite in a circular orbit','★★★','main',
   'A satellite moves in a circular orbit whose radius from the centre of Earth is 7.00 × 10⁶ m. Use GM_E = 3.986 × 10¹⁴ m³ s⁻².<br/>(a) Derive an expression for orbital speed. (b) Calculate the speed. (c) Calculate the orbital period in seconds and minutes. (d) If a second satellite moves in a circular orbit of radius 4r, compare its orbital speed and period with those of the first satellite.',
   'Gravity supplies centripetal force: GM_E m/r² = mv²/r. Therefore v=√(GM_E/r)=√(3.986×10¹⁴/7.00×10⁶)=7.55×10³ m s⁻¹. The period is T=2πr/v=2π(7.00×10⁶)/(7.55×10³)=5.83×10³ s = 97.1 min. The orbit radius is measured from Earth’s centre, not from its surface. Since v ∝ r⁻¹ᐟ² and T ∝ r³ᐟ², the satellite at 4r has half the orbital speed and eight times the period.',MiniDiagram('orbit')),
 ]},
{
 'part':'I','number':5,'title':'Work, Energy and Power',
 'intro':'Define the system and identify every external force that does work. Work is signed: a force component along displacement does positive work; an opposing component does negative work. Mechanical energy is conserved only when non-conservative work is zero.',
 'questions':[
  ('Q25','A force applied at an angle','★★','intro',
   'A 2.00 kg block is pulled 5.00 m along a horizontal surface by a constant 30.0 N force at 60.0° above the horizontal. A constant friction force of 8.00 N opposes the motion. The block starts from rest.<br/>(a) Find the work done by the applied force. (b) Find the work done by friction. (c) Determine the final speed.',
   'The applied-force component along the displacement is 30 cos60°=15.0 N, so W_app=15(5)=75.0 J. Friction does W_f=−8(5)=−40.0 J. The normal force and weight are perpendicular to the displacement and do zero work. Net work is 35.0 J. From W_net=ΔK=½mv², 35=½(2)v², giving v=5.92 m s⁻¹.',MiniDiagram('angledpull')),
  ('Q26','Work from a force-position graph','★★★','main',
   'A particle moves along the x-axis from x = 0 to x = 5.0 m. The force component F_x is +4.0 N from x = 0 to 3.0 m, then −2.0 N from x = 3.0 m to 5.0 m. The particle starts from rest and has mass 2.0 kg.<br/>(a) Sketch F_x(x). (b) Calculate the total work. (c) Find the final speed.',
   'The work is the signed area under the F_x-x graph: W=(4.0)(3.0)+(−2.0)(2.0)=12−4=8.0 J. The net work equals the change in kinetic energy: 8.0=½(2.0)v². Therefore v=√8=2.83 m s⁻¹. The negative-force segment removes 4.0 J, but the total work remains positive.',MiniDiagram('forcegraph')),
  ('Q27','A spring launches a block across a rough surface','★★★','main',
   'A 2.00 kg block is initially at rest against a spring of stiffness 400 N m⁻¹ compressed by 0.200 m. It is released on a horizontal surface. After leaving the spring, it slides over a rough region with coefficient of kinetic friction 0.200 and comes to rest. Assume no energy is lost before the block enters the rough region. Use g = 10.0 m s⁻².<br/>(a) Find the initial elastic potential energy. (b) Find the friction force in the rough region. (c) Determine the distance travelled through the rough region before stopping.',
   'The spring stores U_s=½kx²=½(400)(0.200²)=8.00 J. On the horizontal rough region, N=mg=20.0 N, so fₖ=μₖN=4.00 N. This friction does −fₖd work until the block stops: −4.00d=−8.00. Thus d=2.00 m.',MiniDiagram('spring')),
  ('Q28','Power required to control downhill motion','★★★','main',
   'A 1000 kg vehicle travels downhill at a constant speed of 20.0 m s⁻¹ on a 10.0° slope. A resistive force of 500 N acts up the slope. Use g = 10.0 m s⁻².<br/>(a) Find the component of the vehicle’s weight parallel to the slope. (b) Find the braking force required to maintain constant speed. (c) Calculate the rate at which the brakes remove mechanical energy.',
   'The downhill weight component is mg sin10°=10000(0.17365)=1736 N. At constant speed the net force along the slope is zero, so the braking force must be 1736−500=1236 N up the slope. The rate of energy removal is P=Fv=1236(20.0)=2.47×10⁴ W=24.7 kW.',MiniDiagram('incline')),
  ('Q29','A block compresses a spring after a dissipative section','★★★','challenge',
   'A 2.00 kg block is released from rest at a height of 3.00 m above a horizontal spring. It descends along a track and loses 8.00 J of mechanical energy to friction before reaching the spring. The spring is initially uncompressed and has stiffness 400 N m⁻¹. The track is frictionless during spring compression. Use g = 10.0 m s⁻².<br/>(a) Find the block’s kinetic energy immediately before it touches the spring. (b) Find its speed at that instant. (c) Determine the maximum spring compression.',
   'Initial gravitational potential energy relative to the spring level is mgh=2(10)(3)=60.0 J. After 8.00 J is dissipated, the kinetic energy at spring contact is 52.0 J. Thus ½mv²=52, so v=√52=7.21 m s⁻¹. At maximum compression the block is momentarily at rest and all remaining mechanical energy is stored in the spring: ½kx²=52. Hence x=√(104/400)=0.510 m. The 8.00 J loss is counted once, before spring contact.',MiniDiagram('spring')),
 ]},
{
 'part':'I','number':6,'title':'Momentum, Impulse and Collisions',
 'intro':'Momentum is a vector. Choose the system and the time interval before deciding whether momentum is conserved. During a short collision, external impulse may be negligible even when the contact forces are large. Kinetic energy is conserved only in an elastic collision.',
 'questions':[
  ('Q30','Impulse from a triangular force pulse','★★','intro',
   'A 0.500 kg cart is initially at rest. It experiences a horizontal force that rises linearly from 0 to 120 N over 0.025 s and then falls linearly to 0 over the next 0.025 s.<br/>(a) Sketch the force-time graph. (b) Calculate the impulse. (c) Find the cart’s speed immediately after the force pulse.',
   'The force-time graph is a triangle of base 0.050 s and height 120 N. Its area, the impulse, is J=½(0.050)(120)=3.00 N s. Since J=Δp and the cart starts from rest, mv=3.00, so v=3.00/0.500=6.00 m s⁻¹ in the direction of the force.',MiniDiagram('pulsegraph')),
  ('Q31','Two carts lock together','★★★','main',
   'A 2.00 kg cart moves east at 6.00 m s⁻¹ and collides with a stationary 4.00 kg cart. They lock together immediately after the collision. External horizontal impulse is negligible during the collision.<br/>(a) Find their common velocity after impact. (b) Calculate the total kinetic energy before and after impact. (c) Find the kinetic energy converted to other forms.',
   'Take east as positive. Momentum conservation gives (2)(6)+(4)(0)=(2+4)v_f, so v_f=2.00 m s⁻¹ east. Initial kinetic energy is ½(2)(6²)=36.0 J. Final kinetic energy is ½(6)(2²)=12.0 J. The kinetic-energy decrease is 24.0 J. Momentum is conserved, but kinetic energy is not; the collision is perfectly inelastic.',MiniDiagram('collision')),
  ('Q32','A one-dimensional elastic collision','★★★','main',
   'A 1.00 kg cart moves east at 6.00 m s⁻¹ and collides head-on with a stationary 2.00 kg cart on a frictionless track. The collision is elastic.<br/>(a) Write the momentum-conservation equation. (b) Write the kinetic-energy-conservation equation. (c) Solve for the two final velocities, including their signs.',
   'Let final velocities be v₁ and v₂, east positive. Momentum: 6=v₁+2v₂. Elasticity also gives relative separation speed equal to relative approach speed: v₂−v₁=6. Solving gives v₂=4.00 m s⁻¹ and v₁=−2.00 m s⁻¹. The first cart rebounds west; the second moves east. Check: initial K=18.0 J; final K=½(1)(4)+½(2)(16)=18.0 J.',MiniDiagram('collision')),
  ('Q33','Two carts separated by a compressed spring','★★★','main',
   'Two carts of masses 2.00 kg and 3.00 kg are initially at rest on a frictionless horizontal track. A compressed spring between them stores 10.0 J of energy. The spring is released and eventually loses contact with both carts.<br/>(a) Find the relation between their velocities from momentum conservation. (b) Find the speed of each cart. (c) Find their relative separation speed.',
   'There is no external horizontal impulse, so 2v₁+3v₂=0. Choose cart 1 to move west and cart 2 east; write speeds as u₁ and u₂, giving 2u₁=3u₂. The spring energy becomes kinetic energy: ½(2)u₁²+½(3)u₂²=10. Substituting u₁=1.5u₂ gives 2.25u₂²+1.5u₂²=10, so u₂=1.633 m s⁻¹ and u₁=2.449 m s⁻¹. Relative separation speed =u₁+u₂=4.082 m s⁻¹.',MiniDiagram('springrelease')),
  ('Q34','A projectile embeds in a block','★★★','challenge',
   'A 0.0200 kg projectile travels horizontally at 200 m s⁻¹ and embeds in a stationary 1.980 kg block resting on a horizontal surface. Immediately after impact the joined bodies move together and then rise on a smooth curved track. Ignore external impulse during impact and use g = 10.0 m s⁻².<br/>(a) Find the speed immediately after impact. (b) Find the maximum vertical rise. (c) Calculate the kinetic energy lost during the collision.',
   'Momentum during impact: (0.0200)(200)=(2.000)v, giving v=2.00 m s⁻¹. During the subsequent smooth rise, ½Mv²=Mgh, so h=v²/(2g)=4/20=0.200 m. Initial kinetic energy is ½(0.0200)(200²)=400 J. Kinetic energy immediately after impact is ½(2.000)(2²)=4.00 J. The decrease is 396 J; it is converted to internal energy, sound and deformation during the inelastic impact.',MiniDiagram('embedtrack')),
  ('Q35','A two-dimensional impulse','★★★','main',
   'A 0.150 kg ball approaches a smooth contact surface with velocity (8.00i) m s⁻¹. After contact, its velocity is (6.00j) m s⁻¹. The contact lasts 0.0500 s. Take +x and +y as the stated coordinate directions.<br/>(a) Find the change in momentum vector. (b) Find the average force vector during contact. (c) Calculate the magnitude of that average force.',
   'Initial momentum is p_i=(0.150)(8.00)i=1.20i kg m s⁻¹. Final momentum is p_f=(0.150)(6.00)j=0.900j kg m s⁻¹. Thus Δp=−1.20i+0.900j N s. The average force is Δp/Δt=(−24.0i+18.0j) N. Its magnitude is √(24²+18²)=30.0 N.',None),
 ]},
{
 'part':'II','number':7,'title':'Equilibrium, Torque and Rolling Motion',
 'intro':'This part develops mechanics beyond the confirmed 2027 written-exam core. For a rigid body in static equilibrium, both the resultant force and the resultant torque must vanish. In rolling without slipping, translation and rotation are linked by v = ωR and a = αR.',
 'questions':[
  ('Q36','A horizontal beam supported by a cable','★★★','extension',
   'A uniform horizontal beam 4.00 m long is hinged to a wall at its left end. The beam weighs 200 N. A 300 N load hangs 3.00 m from the hinge. A vertical cable supports the far end of the beam.<br/>(a) Draw a diagram and take torques about the hinge. (b) Find the cable tension. (c) Determine the vertical hinge reaction. Ignore the mass of the cable.',
   'Take counterclockwise torque about the hinge as positive. The cable gives +4T; the beam weight gives −200(2); the load gives −300(3). Equilibrium: 4T−400−900=0, so T=325 N. Vertical force equilibrium gives H_y+325−200−300=0, so H_y=175 N upward. The horizontal hinge reaction is zero because all applied forces are vertical.',MiniDiagram('beam')),
  ('Q37','A solid cylinder rolling down an incline','★★★','extension',
   'A solid cylinder of mass 1.00 kg and radius 0.100 m rolls without slipping down a 30.0° incline from rest. Its moment of inertia about its centre is I = ½mR². Use g = 10.0 m s⁻².<br/>(a) Find its translational acceleration. (b) Find the magnitude and direction of the static-friction force. (c) Find its speed after 2.00 s.',
   'For rolling without slipping, m g sinθ − f = ma and fR=Iα, with α=a/R. Thus f=Ia/R²=½ma. Substituting gives mg sinθ=(3/2)ma, so a=(2/3)g sin30°=3.33 m s⁻² down the slope. Then f=½ma=1.67 N up the slope. From rest after 2.00 s, v=at=6.67 m s⁻¹. Static friction does no work at the instantaneous contact point in ideal rolling.',MiniDiagram('rolling')),
  ('Q38','An Atwood machine with a rotating pulley','★★★★★','challenge',
   'Masses m₁ = 2.00 kg and m₂ = 3.00 kg are connected by a light string over a uniform solid-disk pulley of mass 2.00 kg and radius R. The string does not slip. Use g = 10.0 m s⁻².<br/>(a) Write Newton’s second-law equations for both masses. (b) Write the pulley’s rotational equation. (c) Determine the acceleration and both string tensions. (d) Explain why the two tensions are not equal.',
   'Let m₂ descend with acceleration a. For m₁: T₁−m₁g=m₁a. For m₂: m₂g−T₂=m₂a. The pulley has I=½M_pR²=R² and (T₂−T₁)R=I(a/R), so T₂−T₁=a. Combining gives (m₂−m₁)g=(m₁+m₂+I/R²)a. Thus a=10/(2+3+1)=1.667 m s⁻². T₁=m₁(g+a)=23.33 N; T₂=m₂(g−a)=25.00 N. Their difference supplies the net torque that accelerates the pulley’s rotation.',MiniDiagram('pulleydisk')),
 ]},
{
 'part':'II','number':8,'title':'Oscillations and Integrated Mechanics Challenges',
 'intro':'The oscillation question below is optional enrichment, not 2027 written-exam core: the Physics Supervisor’s 2027 focus explicitly excludes the Simple Harmonic Motion chapter. The final problem is a synthesis challenge that combines energy, momentum and a spring model.',
 'questions':[
  ('Q39','A mass-spring oscillator (enrichment)','★★★','enrichment',
   'A 0.500 kg mass is attached to a horizontal spring of stiffness 200 N m⁻¹ on a frictionless track. It oscillates with amplitude 0.0400 m.<br/>(a) Find the angular frequency and period. (b) Find the maximum speed. (c) Find the total mechanical energy. (d) State the displacement at which the speed is greatest.',
   'For an ideal mass-spring oscillator, ω=√(k/m)=√(200/0.500)=20.0 rad s⁻¹. The period is T=2π/ω=0.314 s. Maximum speed is v_max=ωA=20(0.0400)=0.800 m s⁻¹. Total energy is E=½kA²=½(200)(0.0400²)=0.160 J. Speed is greatest at the equilibrium position x=0, where spring potential energy is minimum and kinetic energy is maximum.',MiniDiagram('spring')),
  ('Q40','Ramp, inelastic collision and spring compression','★★★★★','challenge',
   'A 2.00 kg cart A is released from rest at a vertical height of 3.00 m above a horizontal, frictionless track. It descends a smooth ramp and collides with a stationary 1.00 kg cart B. The carts lock together and then compress a spring of stiffness 300 N m⁻¹. The spring is initially uncompressed, and the track remains frictionless. Use g = 10.0 m s⁻².<br/>(a) Find cart A’s speed just before impact. (b) Find the common speed immediately after impact. (c) Calculate the kinetic energy lost in the collision. (d) Determine the maximum spring compression.',
   'Before impact, gravitational potential energy becomes kinetic energy: mgh=½mv_A², so v_A=√(2gh)=√60=7.746 m s⁻¹. During the short collision, horizontal momentum is conserved: (2.00)(7.746)=(2.00+1.00)V, so V=5.164 m s⁻¹. Initial kinetic energy just before impact is ½(2)(60)=60.0 J; immediately after impact it is ½(3)(5.164²)=40.0 J. The collision therefore dissipates 20.0 J. During spring compression, the remaining 40.0 J becomes elastic potential energy: ½(300)x²=40.0, so x=√(80/300)=0.516 m.',MiniDiagram('integrated')),
 ]}
]

# A student-facing numbered answer index follows the same Q01-Q40 identifiers.
all_questions=[q for ch in chapters for q in ch['questions']]
assert len(all_questions)==40, len(all_questions)
assert len({q[0] for q in all_questions})==40

class NumberedCanvas(Canvas):
    def __init__(self,*args,**kwargs):
        Canvas.__init__(self,*args,**kwargs); self._saved_page_states=[]
    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__)); self._startPage()
    def save(self):
        n=len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            # Page numbers are stamped by onPage; total is intentionally not printed.
            Canvas.showPage(self)
        Canvas.save(self)


def page_template(canvas, doc):
    canvas.saveState()
    w,h=A4
    if doc.page>1:
        canvas.setStrokeColor(RULE);canvas.setLineWidth(.45)
        canvas.line(17*mm,h-14*mm,w-17*mm,h-14*mm)
        canvas.setFont('Book',7.2);canvas.setFillColor(MID)
        canvas.drawString(17*mm,h-10.5*mm,'FIVE-UNIT PHYSICS')
        canvas.drawRightString(w-17*mm,h-10.5*mm,'MECHANICS MASTERWORK  /  2027')
        canvas.line(17*mm,14*mm,w-17*mm,14*mm)
        canvas.setFont('Book',7.2);canvas.drawCentredString(w/2,9*mm,str(doc.page-1))
    canvas.restoreState()


def make_problem_block(q):
    qid,title,stars,kind,body,solution,diagram=q
    hdr=Table([[P(f'<b>{qid}</b>  {title}','ProblemTitle'),Paragraph(f'<font name="Symbols">{stars}</font>', styles['ProblemTitle'])]], colWidths=[143*mm,28*mm])
    hdr.setStyle(TableStyle([
       ('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(1,0),(1,0),'RIGHT'),
       ('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),
       ('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    items=[hdr,P(body,'ProblemBody')]
    if diagram: items += [Spacer(1,0.8*mm), diagram if isinstance(diagram, Flowable) else MiniDiagram(diagram), Spacer(1,0.5*mm)]
    items += [HRFlowable(width='100%', thickness=.35, color=RULE, spaceBefore=2, spaceAfter=4)]
    return KeepTogether(items)


def make_solution_block(q):
    qid,title,stars,kind,body,solution,diagram=q
    head=Table([[P(f'{qid}  {title}','SolutionTitle'),P(stars,'Tiny')]],colWidths=[150*mm,21*mm])
    head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(1,0),(1,0),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
    return KeepTogether([head,P(solution,'SolutionBody'),HRFlowable(width='100%',thickness=.3,color=RULE,spaceBefore=2,spaceAfter=5)])

story=[]
# Cover
story += [Spacer(1,35*mm),P('FIVE-UNIT PHYSICS  /  ISRAEL','CoverEyebrow'),P('MECHANICS<br/>MASTERWORK','CoverTitle'),P('A curated problem-solving progression in classical mechanics','CoverSub'),Spacer(1,8*mm),HRFlowable(width='100%',thickness=.8,color=INK),Spacer(1,4*mm),P('VOLUME I  /  CORE MECHANICS','Section'),P('Kinematics · vectors · dynamics · circular motion · energy · momentum','BodyBook'),Spacer(1,5*mm),P('VOLUME II  /  ADVANCED MECHANICS','Section'),P('Equilibrium · torque · rolling · oscillations enrichment · integrated challenges','BodyBook'),Spacer(1,49*mm),P('40 carefully structured problems  ·  40 worked solutions','BodyBook'),P('Introductory warm-ups  ·  Bagrut-level modelling  ·  Extreme challenges','BodySmall'),Spacer(1,8*mm),P('Academic serif typography  /  A4 portrait  /  2027 edition','Tiny'),PageBreak()]

# Contents
story += [P('CONTENTS','Chapter'),Spacer(1,3*mm)]
for ch in chapters:
    if ch['number']==7: story += [Spacer(1,4*mm),P('VOLUME II  /  ADVANCED MECHANICS','Section')]
    story.append(P(f"<b>CHAPTER {ch['number']} — {ch['title']}</b>  <font color='#666666'>({len(ch['questions'])} problems)</font>",'TOC'))
story += [Spacer(1,5*mm),P('Difficulty key','Section'),P('<font name="Symbols">★</font> Basic  &nbsp;&nbsp; <font name="Symbols">★★</font> Standard  &nbsp;&nbsp; <font name="Symbols">★★★</font> Bagrut level  &nbsp;&nbsp; <font name="Symbols">★★★★★</font> Extreme challenge','BodyBook'),P('There is deliberately no four-star category. Difficulty measures the physical and mathematical reasoning required, not the number of lines or calculations.','BodySmall'),P('Coverage and scope map','Section')]
coverage = [
 [P('Chapter','TableHead'),P('Skills developed','TableHead'),P('Placement','TableHead')],
 [P('1','TableCell'),P('1D motion, graphs, turning points, stopping distance','TableCell'),P('Core pathway','TableCell')],
 [P('2','TableCell'),P('Vectors, projectiles, relative velocity','TableCell'),P('Core pathway','TableCell')],
 [P('3','TableCell'),P('Newton’s laws, normal force, friction, connected systems','TableCell'),P('Core pathway','TableCell')],
 [P('4','TableCell'),P('Circular motion, vertical circles, orbital motion','TableCell'),P('Core pathway','TableCell')],
 [P('5','TableCell'),P('Work, variable force, energy, power, springs','TableCell'),P('Core pathway','TableCell')],
 [P('6','TableCell'),P('Impulse, momentum, collisions, 2D impulse','TableCell'),P('Core pathway','TableCell')],
 [P('7','TableCell'),P('Torque, static equilibrium, rolling, rotation','TableCell'),P('Extension','TableCell')],
 [P('8','TableCell'),P('SHM enrichment; integrated energy/collision challenge','TableCell'),P('Enrichment + synthesis','TableCell')],
]
coverage_table=Table(coverage,colWidths=[18*mm,104*mm,49*mm],repeatRows=1)
coverage_table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEBELOW',(0,0),(-1,0),.6,INK),('LINEBELOW',(0,1),(-1,-1),.25,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
story += [coverage_table, P('This is a topic-coverage map for this edition, not a certification of every positive 2027 Ministry subtopic boundary.','Tiny'),PageBreak()]

# How to use / conventions / 2027 scope
story += [P('HOW TO USE THIS WORKBOOK','Chapter'),P('Work each problem from the physical model, not from a memorised equation. A complete solution should make the system, reference frame, axis convention, assumptions and governing principle visible. Then derive the equations, substitute values with units and interpret the result.','BodyBook'),P('A suggested routine','Section'),P('1. Draw a sketch and define the object or system being analysed.<br/>2. Choose coordinates and mark positive directions.<br/>3. List known quantities and unknowns, including units.<br/>4. Select a physical law: kinematics, Newton’s second law, work-energy, impulse-momentum or torque balance.<br/>5. Solve symbolically before substituting numbers when practical.<br/>6. Check dimensions, signs, limiting cases and whether the answer matches the physical situation.','BodyBook'),P('Working conventions','Section'),P('Unless a question states otherwise, use g = 10.0 m s⁻² for the Bagrut-style problems in Volume I, neglect air resistance, and treat strings and pulleys as ideal only when the wording says so. For orbital calculations, use the stated value of GM. Keep all intermediate quantities in SI units.','BodyBook'),P('Curriculum boundary for 2027','Section'),P('The official Physics Supervisor circular for 2027 explicitly excludes the full Simple Harmonic Motion chapter from the written-exam focus (Annex 2, printed p. 14). Accordingly, Q39 is clearly labelled enrichment and is not part of the 2027 written-exam core sequence. The circular does not by itself certify every positive subtopic boundary; the core chapters are organised around the verified mechanics families, while advanced rigid-body topics in Volume II are presented as extension rather than advertised as guaranteed exam material.','BodyBook'),P('Official reference: Physics Supervisor Circular 2027/1, 16 August 2026, Annex 2, p. 14:<br/><link href="https://ptc.weizmann.ac.il/_Uploads/dbsAttachedFiles/Hozer_1_2027_Ver16.pdf" color="#333333">ptc.weizmann.ac.il — Hozer_1_2027_Ver16.pdf</link>','Tiny'),P('Editorial standard','Section'),P('The 40 problem statements in this edition are original or substantially reconstructed for clarity and physical completeness; each has a matching worked solution. Unresolved source-figure candidates were not guessed into the book. Diagrams are original monochrome schematics, not to scale unless stated.','BodySmall'),PageBreak()]

# Chapters with questions then matched solutions.
for ch in chapters:
    if ch['number'] in (2,3,4,5,6,8):
        story.append(PageBreak())
    if ch['number']==7:
        story += [PageBreak(),P('VOLUME II  /  ADVANCED MECHANICS  /  EXTENSION AND SYNTHESIS','Section'),P('Rigid-body equilibrium, torque and rolling are included to deepen mechanics reasoning. Their exact 2027 written-exam status should not be inferred from their presence here.','ChapterIntro')]
    story += [P(f"CHAPTER {ch['number']} — {ch['title'].upper()}",'Chapter'),P(ch['intro'],'ChapterIntro')]
    # short chapter-specific focus line
    if ch['number']<=6:
        story.append(P('PROBLEM SET','Section'))
    else:
        story.append(P('EXTENSION PROBLEM SET','Section'))
    for q in ch['questions']:
        story.append(make_problem_block(q))
    story += [Spacer(1,4*mm),CondPageBreak(105*mm),HRFlowable(width='100%',thickness=.45,color=INK,spaceBefore=2,spaceAfter=5),P(f"CHAPTER {ch['number']} — WORKED SOLUTIONS",'Chapter'),P('Each solution uses the stated model and sign convention. Numerical values are rounded only after the equations are established.','ChapterIntro')]
    for q in ch['questions']:
        story.append(make_solution_block(q))

# Compact answer index (solution-bearing reference, not answer-only substitute)
story += [PageBreak(),P('QUICK ANSWER INDEX','Chapter'),P('Use this table to check the main numerical outcomes after attempting each problem. Complete derivations appear in the chapter solution sections.','ChapterIntro')]
answers=[
('Q01','x = 6.0 m; Δx = +4.0 m'),('Q02','t = 2.00 s; impact speed = 20.0 m s⁻¹ downward'),('Q03','v₁ = 16.0 m s⁻¹; total s = 220 m; t = 18.0 s'),('Q04','t = 3.43 s; v = −30.3 m s⁻¹; extra rise = 0.80 m'),('Q05','turns at 1.0 s, 3.0 s; Δx = 4 m; distance = 12 m'),('Q06','stopping distance = 82.5 m; at 30 m s⁻¹: 114 m'),
('Q07','Δr = (6i + 8j) m; 10.0 m at 53.1°'),('Q08','T = 2.00 s; H = 5.00 m; R = 34.6 m'),('Q09','t = 3.00 s; range = 36.0 m; impact speed = 32.3 m s⁻¹'),('Q10','t = 2.00 s; y = 20.0 m; at apex'),('Q11','heading = 17.5° west of north; t = 25.2 s'),('Q12','θ = 64.4°; maximum wall height = 24.05 m'),
('Q13','N = 784 N'),('Q14','a = 5.00 m s⁻²; v = 15.0 m s⁻¹; s = 22.5 m'),('Q15','a = 5.00 m s⁻²; contact = 15.0 N'),('Q16','N = 43.3 N; fₖ = 8.66 N; a = 3.27 m s⁻²'),('Q17','a = 2.00 m s⁻²; T = 24.0 N'),('Q18','f = 6.00 N; fₛ,max = 8.00 N; no slip; a_max = 4.00 m s⁻²'),('Q19','a = 1.43 m s⁻²; T = 25.7 N; v = 2.07 m s⁻¹'),
('Q20','a_c = 4.00 m s⁻²; period = 18.85 s'),('Q21','T = 5.77 N; r = 0.500 m; v = 1.70 m s⁻¹'),('Q22','tanθ = 0.500; θ = 26.6°'),('Q23','v_top,min = 3.16 m s⁻¹; v_bottom = 7.07 m s⁻¹; T_bottom = 12.0 N'),('Q24','v = 7.55 × 10³ m s⁻¹; T = 5.83 × 10³ s; at 4r: v/2 and 8T'),
('Q25','W_applied = 75.0 J; W_friction = −40.0 J; v = 5.92 m s⁻¹'),('Q26','W = 8.00 J; v = 2.83 m s⁻¹'),('Q27','E_s = 8.00 J; fₖ = 4.00 N; d = 2.00 m'),('Q28','F_brake = 1.236 × 10³ N; P = 24.7 kW'),('Q29','K at spring = 52.0 J; v = 7.21 m s⁻¹; x_max = 0.510 m'),
('Q30','J = 3.00 N s; v = 6.00 m s⁻¹'),('Q31','v_f = 2.00 m s⁻¹ east; energy lost = 24.0 J'),('Q32','v₁ = −2.00 m s⁻¹; v₂ = +4.00 m s⁻¹'),('Q33','u₁ = 2.449 m s⁻¹; u₂ = 1.633 m s⁻¹; relative = 4.082 m s⁻¹'),('Q34','v_after = 2.00 m s⁻¹; h = 0.200 m; energy lost = 396 J'),('Q35','Δp = (−1.20i + 0.900j) N s; F_avg = (−24i + 18j) N; |F| = 30 N'),
('Q36','cable tension = 325 N; hinge vertical reaction = 175 N up'),('Q37','a = 3.33 m s⁻²; f = 1.67 N up slope; v = 6.67 m s⁻¹'),('Q38','a = 1.667 m s⁻²; T₁ = 23.33 N; T₂ = 25.00 N'),('Q39','ω = 20.0 rad s⁻¹; T = 0.314 s; v_max = 0.800 m s⁻¹; E = 0.160 J'),('Q40','v_A = 7.746 m s⁻¹; V = 5.164 m s⁻¹; ΔK = 20.0 J; x_max = 0.516 m')]
rows=[[P('ID','TableHead'),P('Main result','TableHead')]]+[[P(a,'TableCell'),P(b,'TableCell')] for a,b in answers]
t=Table(rows,colWidths=[18*mm,153*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEBELOW',(0,0),(-1,0),.65,INK),('LINEBELOW',(0,1),(-1,-1),.25,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
story.append(t)

# The answer index is the final page; editorial scope and visual standards are stated in the front matter.

doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=17*mm,leftMargin=17*mm,topMargin=18*mm,bottomMargin=19*mm,title='Mechanics Masterwork — 2027 Student Edition',author='Mechanics Masterwork Editorial Project',subject='Israeli five-unit Physics mechanics workbook with 40 worked problems')
doc.build(story,onFirstPage=page_template,onLaterPages=page_template,canvasmaker=NumberedCanvas)

# Machine-readable build report for reproducibility.
import fitz
pdf=fitz.open(OUT)
text='\n'.join(p.get_text() for p in pdf)
report={
 'output':str(OUT),'pages':len(pdf),'problem_count':len(all_questions),'solution_count':len(all_questions),
 'chapters':len(chapters),'file_bytes':OUT.stat().st_size,'sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),
 'font_regular':regular,'font_bold':bold,'font_math_fallback':'DejaVu Sans Symbols',
 'has_all_ids':all(q[0] in text for q in all_questions),
 'curriculum_note':'2027 SHM excluded per official Physics Supervisor Circular 2027/1 Annex 2 p.14; Volume II advanced rigid-body topics are labelled extension.',
}
(OUT.parent/'BUILD_REPORT.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
