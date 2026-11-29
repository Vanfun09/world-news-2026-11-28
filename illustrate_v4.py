from PIL import Image, ImageDraw, ImageFont
import math, random

W=H=1024
BG=(246,243,235); INK=(19,33,47); PAPER=(255,254,248); NAVY=(16,34,52)
RED=(201,60,45); GOLD=(235,184,86); TEAL=(74,145,145); BLUE=(76,125,158)
MUTED=(100,107,110); RULE=(214,208,195); PALE=(231,226,214)
SANS='C:/Windows/Fonts/arial.ttf'; BOLD='C:/Windows/Fonts/arialbd.ttf'; SERIF='C:/Windows/Fonts/georgiab.ttf'
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); rng=random.Random(281128)
def ft(f,s): return ImageFont.truetype(f,s)
def tx(x,y,s,n=15,c=INK,f=SANS): d.text((x,y),s,font=ft(f,n),fill=c)
def cap(x,y,s,n=9,c=MUTED): tx(x,y,s.upper(),n,c,BOLD)
def ln(x,y,X,Y,c=RULE,w=1): d.line((x,y,X,Y),fill=c,width=w)
def rr(b,r,c,o=None,w=1): d.rounded_rectangle(b,radius=r,fill=c,outline=o,width=w)
def poly(p,c): d.polygon(p,fill=c)
def dot(x,y,r,c): d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def star(x,y,r,c):
 p=[]
 for i in range(10):
  a=-math.pi/2+i*math.pi/5; z=r if i%2==0 else r*.4; p.append((x+math.cos(a)*z,y+math.sin(a)*z))
 d.polygon(p,fill=c)
for _ in range(720):
 x=rng.randrange(W); y=rng.randrange(H); d.point((x,y),fill=(239,235,225) if rng.random()<.8 else (250,248,241))

# Masthead: date and headline read first, a distinctive red atlas mark.
rr((38,27,79,68),20,RED); tx(50,31,'A',24,PAPER,SERIF)
tx(92,23,'ATLAS',28,INK,SERIF); cap(94,52,'WORLD DESK  /  THE SATURDAY EDITION',9,MUTED)
ln(38,77,986,77,INK,2); cap(41,90,'SATURDAY  ·  28 NOVEMBER 2026',12,RED)
tx(40,108,'THE WORLD',45,INK,SERIF); tx(40,151,'TODAY',45,INK,SERIF)
rr((735,99,984,190),10,INK); cap(754,112,'THE GLOBAL PICTURE',10,GOLD)
tx(754,134,'Six stories. One day.',21,PAPER,SERIF); tx(754,163,'Scenes, facts & attributed claims',10,(214,222,220),SANS)

# Lead: Kunar school blast, with a large, original and non-graphic illustration.
rr((39,204,985,421),14,NAVY); cap(57,217,'THE LEAD  /  KUNAR, AFGHANISTAN',10,GOLD)
rr((56,239,418,405),8,(28,49,66))
for i in range(22): dot(69+(i*71)%334,250+(i*43)%109,1 if i%3 else 2,(112,137,144))
d.ellipse((358,249,379,270),fill=GOLD); d.ellipse((366,244,385,264),fill=(28,49,66))
poly([(65,385),(111,375),(164,389),(211,375),(268,387),(324,376),(407,391),(407,405),(65,405)],(48,70,80))
poly([(82,334),(135,303),(188,327),(230,306),(278,329),(330,308),(392,339),(392,386),(82,386)],(228,215,187))
poly([(77,335),(135,294),(188,319),(230,298),(282,321),(331,301),(400,331),(392,346),(330,321),(278,340),(230,319),(188,339),(135,313),(82,350)],(185,146,105))
poly([(224,303),(243,311),(233,324),(253,336),(238,346),(219,330)],(28,49,66)); ln(229,309,246,332,(245,225,192),3); ln(238,320,225,338,(245,225,192),2)
for x in (99,149,298,346):
 rr((x,351,x+30,376),3,(57,101,117),(203,198,181),1); ln(x+15,351,x+15,376,(215,207,188),1); ln(x,363,x+30,363,(215,207,188),1)
rr((214,366,244,386),3,(112,82,60)); dot(237,377,2,GOLD)
rr((63,365,83,390),4,(242,235,218)); ln(73,370,73,385,RED,4); ln(67,378,79,378,RED,4)
ln(439,236,439,401,(72,94,105),2)
cap(460,240,'SCHOOL BLAST  /  OFFICIALS REPORT',10,GOLD)
tx(459,257,'A school shaken',27,PAPER,SERIF); tx(459,286,'by a deadly blast',27,PAPER,SERIF)
tx(461,322,'10',48,GOLD,SERIF); tx(523,339,'REPORTED KILLED',12,PAPER,BOLD)
ln(460,369,955,369,(76,95,107),1); tx(460,378,'110 injured · most were children',14,PAPER,BOLD)
tx(460,399,'Cause under investigation  /  AP · local officials',9,(203,215,217),SANS)

# Six small pictorial desks, arranged in two columns and three rows.
def scene_box(x,y,w,h,c): rr((x,y,x+w,y+h),6,c)
def taiwan(x,y,w,h):
 scene_box(x,y,w,h,(224,237,232)); d.ellipse((x+8,y+7,x+28,y+27),fill=GOLD)
 poly([(x+20,y+h-10),(x+25,y+h-26),(x+31,y+h-30),(x+35,y+h-20),(x+40,y+h-25),(x+46,y+h-11)],RED)
 poly([(x+67,y+h-9),(x+72,y+20),(x+126,y+20),(x+131,y+h-9)],(47,76,88)); rr((x+81,y+29,x+118,y+h-17),2,PAPER)
 ln(x+87,y+42,x+95,y+50,TEAL,3); ln(x+95,y+50,x+111,y+33,TEAL,3); tx(x+82,y+h-16,'VOTE',7,PAPER,BOLD)
def victoria(x,y,w,h):
 scene_box(x,y,w,h,(224,235,234)); ln(x+6,y+h-11,x+w-6,y+h-11,(66,91,93),2)
 for bx,bh,bw in [(9,28,21),(35,40,20),(62,25,19),(86,35,20),(112,20,20)]:
  rr((x+bx,y+h-11-bh,x+bx+bw,y+h-11),2,(73,105,109))
  for wy in range(y+h-11-bh+5,y+h-15,8): dot(x+bx+5,wy,1,GOLD)
 rr((x+w-47,y+5,x+w-7,y+27),3,PAPER,TEAL,1); ln(x+w-40,y+16,x+w-32,y+22,RED,2); ln(x+w-32,y+22,x+w-16,y+9,RED,2)
def myanmar(x,y,w,h):
 scene_box(x,y,w,h,(239,228,209)); ln(x+7,y+h-10,x+w-7,y+h-10,(83,88,84),2)
 poly([(x+15,y+40),(x+53,y+8),(x+92,y+40)],RED); ln(x+19,y+41,x+19,y+h-10,(102,79,62),2); ln(x+87,y+41,x+87,y+h-10,(102,79,62),2); ln(x+22,y+43,x+84,y+43,GOLD,2)
 for xx in (33,53,73): dot(x+xx,y+48,2,GOLD); ln(x+xx,y+50,x+xx,y+h-11,(102,79,62),1)
 poly([(x+107,y+12),(x+131,y+8),(x+119,y+17),(x+140,y+20),(x+115,y+20),(x+103,y+28)],INK)
 for i in range(4): dot(x+101-i*6,y+28+i*2,1,RED)
def ukraine(x,y,w,h):
 scene_box(x,y,w,h,(227,232,232)); ln(x+6,y+h-11,x+w-6,y+h-11,(63,84,95),2)
 for bx,top,bw in [(8,25,23),(35,18,27),(67,27,21),(92,15,25)]:
  rr((x+bx,y+top,x+bx+bw,y+h-11),2,(64,87,101))
  for wx in range(x+bx+5,x+bx+bw-2,8):
   for wy in range(y+top+6,y+h-15,9): dot(wx,wy,1,(221,184,111))
 for dx,dy in [(38,10),(90,8)]: ln(x+dx-8,y+dy,x+dx+8,y+dy,RED,2); dot(x+dx,y+dy,2,RED); ln(x+dx,y+dy+2,x+dx,y+dy+6,RED,1)
 for i in range(4): dot(x+110+i*4,y+12+i*2,1,RED)
def gaza(x,y,w,h):
 scene_box(x,y,w,h,(230,236,233)); ln(x+6,y+h-10,x+w-6,y+h-10,(70,90,94),2)
 # clinic, cross, two guarded silhouettes
 rr((x+12,y+25,x+78,y+h-10),3,(230,222,201)); poly([(x+8,y+27),(x+44,y+7),(x+82,y+27)],(186,145,105))
 rr((x+34,y+33,x+58,y+57),2,PAPER); ln(x+46,y+37,x+46,y+53,RED,3); ln(x+38,y+45,x+54,y+45,RED,3)
 for px in (94,119):
  d.ellipse((x+px,y+29,x+px+10,y+39),fill=(64,79,86)); rr((x+px-2,y+39,x+px+12,y+h-11),4,(64,79,86))
 # careful boundary marker
 for i in range(5): ln(x+139+i*4,y+18,x+139+i*4,y+h-12,(196,94,78),1)
def shopping(x,y,w,h):
 scene_box(x,y,w,h,(242,230,207)); ln(x+5,y+h-10,x+w-5,y+h-10,(121,102,76),2)
 rr((x+20,y+28,x+87,y+h-11),5,RED); d.arc((x+35,y+9,x+73,y+45),180,360,fill=INK,width=3)
 tx(x+30,y+39,'SALE',11,PAPER,BOLD); tx(x+94,y+13,'$13.1B',18,INK,SERIF); tx(x+94,y+38,'+11%',14,TEAL,BOLD)
 ln(x+96,y+58,x+143,y+58,(121,102,76),1)
 for bx,bh in [(100,9),(111,15),(122,23),(133,31)]: rr((x+bx,y+55-bh,x+bx+6,y+55),1,GOLD)

panels=[
(39,437,458,559,RED,'EAST ASIA  /  TAIWAN','DPP wins 10 of 22','KMT holds Taipei · AP / DW',taiwan),
(497,437,985,559,BLUE,'OCEANIA  /  VICTORIA','Labor out after 12 years','Coalition wins · Reuters / AP',victoria),
(39,571,458,693,GOLD,'SOUTHEAST ASIA  /  MYANMAR','21 killed at wedding*','Five children · AFP witness estimate',myanmar),
(497,571,985,693,TEAL,'UKRAINE  /  DRONE WAR','10 civilians reported killed','Russia claims 1,246 downed · AP',ukraine),
(39,705,458,827,BLUE,'GAZA  /  MSF CLINIC','Two staff killed, MSF says','Israeli military disputes account · AP',gaza),
(497,705,985,827,RED,'BLACK FRIDAY  /  UNITED STATES','$13.1bn online · record','Sales rose 11% · Adobe / AP',shopping)]
for x,y,x2,y2,accent,label,title,sub,scene in panels:
 w=x2-x; h=y2-y
 rr((x,y,x2,y2),9,PAPER,RULE,1); d.rounded_rectangle((x,y,x+6,y2),radius=3,fill=accent)
 cap(x+15,y+8,label,8,accent); scene(x+13,y+25,150,84); text_x=x+176
 tx(text_x,y+36,title,15,INK,SERIF); tx(text_x,y+62,sub,9,MUTED,SANS)
 dot(x2-16,y+13,3,accent)

# Bottom rail: place pins on an original map, plus three clean wire flags.
cap(41,840,'THE DAY, PLACED',9,RED); cap(41,852,'Schematic · datelines, not borders',7,MUTED)
rr((39,866,351,968),7,(239,237,226),RULE,1)
for yy in (887,908,929,950): ln(50,yy,340,yy,(221,220,210),1)
poly([(55,896),(66,881),(85,877),(100,884),(116,881),(131,890),(126,900),(112,905),(105,916),(92,914),(83,925),(73,919),(68,907),(59,906)],(190,207,198))
poly([(103,919),(117,921),(127,933),(123,948),(133,957),(126,964),(115,952),(112,937),(104,927)],(190,207,198))
poly([(155,887),(167,881),(179,886),(184,894),(174,899),(162,896)],(190,207,198))
poly([(166,908),(184,903),(196,910),(194,923),(187,938),(180,954),(171,944),(166,929),(160,918)],(190,207,198))
poly([(200,885),(215,875),(237,879),(249,874),(266,882),(286,879),(309,889),(320,897),(310,905),(293,907),(282,918),(269,914),(258,925),(245,921),(233,927),(224,914),(212,909),(203,898)],(190,207,198))
poly([(283,930),(298,926),(313,932),(317,941),(308,949),(296,946),(288,940)],(190,207,198))
for px,py,c in [(79,899,RED),(123,908,RED),(187,897,TEAL),(229,907,GOLD),(282,907,RED),(260,923,GOLD),(307,939,BLUE)]: dot(px,py,3,c); dot(px,py,1,PAPER)
cap(51,951,'AMERICAS  ·  EUROPE  ·  ASIA  ·  OCEANIA',6,MUTED)
cap(365,840,'THE WIRE  /  MORE OF THE DAY',9,RED)
rr((362,866,985,968),7,PAPER,RULE,1)
wire=[('KOREA POST','113,855 records in one-day data sample.  Yonhap'),('FALKLANDS','ITLOS rejects Sea Lion halt bid, 18–3.  AP / Reuters'),('YEMEN','Ship crew safe after armed boarding.  AP / UKMTO'),('CALIFORNIA','M5.0 near Los Angeles; no initial injuries.  AP')]
y=872
for i,(tag,story) in enumerate(wire):
 cap(372,y,tag,7,TEAL if i%2 else RED); tx(465,y-1,story,8,INK,SANS)
 if i<3: ln(372,y+20,975,y+20,(227,223,214),1)
 y+=23

ln(39,978,985,978,INK,1)
tx(41,984,'AP · Reuters · AFP · Yonhap · Adobe  /  28 Nov 2026  /  *AFP witness estimate, not independently verified',7,MUTED,SANS)
for r in (5,9): d.ellipse((972-r,987-r,972+r,987+r),outline=RED,width=1)
star(972,987,4,RED)
im.save('entry.png',format='PNG',optimize=True,compress_level=9)
