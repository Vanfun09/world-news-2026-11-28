from PIL import Image, ImageDraw, ImageFont
import math, random

W=H=1024
im=Image.new('RGB',(W,H),(244,241,232))
d=ImageDraw.Draw(im)
INK=(24,35,48); NAVY=(16,32,49); PAPER=(244,241,232); WHITE=(255,253,247)
RED=(201,65,52); GOLD=(231,178,83); TEAL=(88,159,153); MUTED=(99,107,111)
SERIF='C:/Windows/Fonts/georgiab.ttf'; SREG='C:/Windows/Fonts/georgia.ttf'
SANS='C:/Windows/Fonts/arial.ttf'; BOLD='C:/Windows/Fonts/arialbd.ttf'

def font(path,size): return ImageFont.truetype(path,size)
def text(x,y,s,size=20,color=INK,path=SANS): d.text((x,y),s,font=font(path,size),fill=color)
def centered(x,y,s,size,color,path=SANS):
    f=font(path,size); b=d.textbbox((0,0),s,font=f); d.text((x-(b[2]-b[0])/2,y),s,font=f,fill=color)
def rule(x1,y1,x2,y2,fill=INK,width=2): d.line((x1,y1,x2,y2),fill=fill,width=width)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def caps(x,y,s,size=14,color=MUTED): text(x,y,s.upper(),size,color,BOLD)

# Quiet paper grain, seeded so the same source always yields the same image.
rng=random.Random(28)
for _ in range(1450):
    x=rng.randrange(W); y=rng.randrange(H)
    c=(231,227,217) if rng.random()<.78 else (250,248,241)
    d.point((x,y),fill=c)

# Masthead
rr((48,34,96,82),24,RED)
centered(72,40,'A',30,WHITE,SERIF)
text(111,35,'ATLAS',31,INK,SERIF)
text(112,66,'WORLD DESK',11,MUTED,BOLD)
rr((753,42,976,78),18,INK)
centered(864,51,'SATURDAY  ·  28 NOV 2026',14,WHITE,BOLD)
rule(48,101,976,101,INK,2)

# Front-page headline
text(52,119,'A WORLD',59,INK,SERIF)
text(52,177,'UNDER PRESSURE',59,INK,SERIF)
rr((754,136,975,220),10,(232,225,210))
caps(773,151,'THE DAY IN FIVE',13,RED)
text(773,174,'Stories shaping',18,INK,SANS)
text(773,196,'a restless world.',18,INK,SANS)
text(55,249,'CONFLICT, CIVIC VOICE & A RECORD-BREAKING SHOPPING DAY',14,MUTED,BOLD)

# Lead panel
rr((42,281,982,647),18,NAVY)
# Atmospheric arcs behind the illustration
for rad in (250,205,160):
    d.arc((48-rad//3,320-rad//3,48+rad*2,320+rad*2),205,330,fill=(38,59,76),width=2)
for i in range(25):
    x=77+(i*67)%420; y=330+(i*43)%276
    d.ellipse((x,y,x+2,y+2),fill=(83,108,119))
rr((67,304,241,331),13,RED)
centered(154,309,'THE LEAD · AFGHANISTAN',12,WHITE,BOLD)

# Stylized school and rescue scene, built from original vector shapes.
# Ground and road
rule(80,594,503,594,(82,107,119),2)
d.polygon([(90,590),(150,570),(235,590),(314,572),(411,590),(486,578),(503,594),(90,594)],fill=(36,57,72))
# School body, broken roofline
school=(118,451,404,574)
d.rectangle(school,fill=(231,216,185))
d.polygon([(109,453),(174,413),(236,448),(283,422),(346,451),(410,441),(404,458),(118,466)],fill=(201,170,127))
# Roof break and exposed rafters
d.polygon([(278,424),(307,432),(290,446),(319,454),(298,464),(269,450)],fill=NAVY)
rule(279,427,302,451,(247,228,190),4); rule(289,432,275,451,(247,228,190),3)
# Door and windows
for bx in (137,194,336,378):
    d.rectangle((bx,475,bx+35,513),fill=(56,91,108))
    rule(bx+17,475,bx+17,513,(218,207,181),2); rule(bx,494,bx+35,494,(218,207,181),2)
d.rectangle((243,499,277,574),fill=(104,78,59))
d.ellipse((268,535,272,539),fill=GOLD)
# Safe, non-graphic rescue symbols
rr((92,523,116,559),4,(217,224,208))
rr((98,530,110,552),2,TEAL); rule(99,539,109,539,WHITE,2)
# Small aid cross in the sky
rr((430,386,473,429),11,(245,241,226))
rule(451,394,451,421,RED,6); rule(438,408,464,408,RED,6)
# location label
rr((88,355,191,383),13,(34,57,73))
d.ellipse((101,364,111,374),fill=GOLD)
text(120,360,'KUNAR',12,WHITE,BOLD)

# Lead story data at right
rule(523,322,523,610,(76,99,114),2)
caps(550,316,'SCHOOL BLAST · KUNAR',14,GOLD)
text(550,344,'AT LEAST',13,GOLD,BOLD)
text(548,357,'10',82,WHITE,SERIF)
text(655,382,'REPORTED',17,(211,221,222),BOLD)
text(655,404,'KILLED',24,WHITE,BOLD)
rule(550,456,943,456,(75,98,113),2)
text(550,468,'110',52,GOLD,SERIF)
text(650,483,'INJURED',20,WHITE,BOLD)
text(550,532,'Most victims were children, officials said.',17,(220,225,222),SANS)
text(550,562,'Cause under investigation; blast near a depot.',15,(172,190,194),SANS)
text(550,604,'SOURCE  AP · LOCAL OFFICIALS',11,(145,170,179),BOLD)

# Four compact world desk briefs
cards=[
 (43,670,500,808,RED,'EUROPE','TIRANA, ALBANIA','Protests turn violent','Students and thousands of demonstrators\ncall for Prime Minister Rama to resign.','AP · REUTERS'),
 (524,670,981,808,TEAL,'EAST ASIA','TAIWAN VOTES','10 of 22 local races','The ruling DPP gains ground, but loses\nthe Taipei mayoral race.','AP · THE GUARDIAN'),
 (43,824,500,962,GOLD,'WAR','UKRAINE','Drone war intensifies','At least 10 reported killed. Russia says\nit downed 1,246 drones overnight.','AP · OFFICIAL CLAIM'),
 (524,824,981,962,RED,'ECONOMY','BLACK FRIDAY','$13.1bn online','US online sales hit a record, up 11%\nfrom a year earlier.','ADOBE ANALYTICS · AP')]
for x1,y1,x2,y2,accent,tag,place,title,body,source in cards:
    rr((x1,y1,x2,y2),13,WHITE,outline=(222,216,204),width=1)
    d.rounded_rectangle((x1,y1,x1+8,y2),radius=4,fill=accent)
    caps(x1+23,y1+12,tag,11,accent)
    text(x1+23,y1+32,place,12,MUTED,BOLD)
    text(x1+23,y1+51,title,24,INK,SERIF)
    text(x1+23,y1+84,body.split('\n')[0],15,INK,SANS)
    text(x1+23,y1+103,body.split('\n')[1],15,INK,SANS)
    text(x2-136,y2-21,source,9,MUTED,BOLD)

# Source note and restrained sign-off
rule(48,980,976,980,(190,184,171),1)
text(52,987,'28 NOV 2026  ·  AP / REUTERS / THE GUARDIAN  ·  ATTRIBUTED REPORTS',10,MUTED,BOLD)
text(866,985,'ATLAS  /  01',10,RED,BOLD)

im.save('entry.png',format='PNG',optimize=True,compress_level=9)
