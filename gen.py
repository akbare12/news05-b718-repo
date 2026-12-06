from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
img=Image.new('RGB',(W,H),(246,241,230)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.truetype(FD+'DejaVuSans.ttf',s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); B=lambda s:F('DejaVuSans-Bold.ttf',s); R=lambda s:F('DejaVuSans.ttf',s)
INK=(24,28,38); TEAL=(10,58,64); RED=(178,32,38); GOLD=(196,138,28); PAPER=(252,249,242); MUT=(92,96,104)
def wrap(t,f,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,mw,fill=INK,lh=None,maxl=9):
    lh=lh or int(f.size*1.18)
    for i,ln in enumerate(wrap(t,f,mw)[:maxl]): d.text((x,y+i*lh),ln,font=f,fill=fill)
    return y+min(len(wrap(t,f,mw)),maxl)*lh
def pill(x,y,t,fill):
    f=B(9); w=d.textlength(t,font=f)+14
    d.rounded_rectangle([x,y,x+w,y+16],8,fill=fill); d.text((x+7,y+3),t,font=f,fill=(255,255,255)); return x+w
def num(x,y,n,fill=RED):
    d.ellipse([x,y,x+26,y+26],fill=fill); s=str(n); f=B(13)
    d.text((x+13-d.textlength(s,font=f)/2,y+5),s,font=f,fill=(255,255,255))
# masthead - deep teal, gold rule (unique luminance)
d.rectangle([0,0,W,104],fill=TEAL); d.rectangle([0,104,W,110],fill=GOLD)
d.text((22,10),'THE WORLD IN ONE PAGE',font=B(15),fill=(255,214,120))
d.text((20,32),'Saturday 5 December 2026',font=SER(42),fill=(255,255,255))
d.text((790,18),'29 STORIES',font=B(20),fill=(255,255,255)); d.text((790,46),'13 PICTURED',font=B(20),fill=(255,214,120))
d.text((790,74),'one page  •  one day',font=R(12),fill=(210,230,230))
# ticker
d.rectangle([0,110,W,134],fill=RED)
d.text((14,115),'LIVE WIRE  •  Gambia votes with marbles  •  Kyiv barrage: 123 drones + 25 cruise missiles  •  Hormuz jet down, pilot rescued  •  Bitcoin below $50k',font=B(12),fill=(255,255,255))
# KPI strip
kpis=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','Fujian tunnel dead'),('5 + ~30','Reko Diq dead/hostages'),('1961','last US military exec.'),('3rd','night over Riyadh')]
x=12
for v,l in kpis:
    w=140 if v!='5 + ~30' else 158
    d.rounded_rectangle([x,142,x+w,186],8,fill=PAPER,outline=(205,196,175))
    d.text((x+8,146),v,font=B(19),fill=TEAL); text(x+8,168,l,R(10),w-14,MUT,12,1); x+=w+6
# --- scenes (simple bold vector motifs, each distinct) ---
def scene(kind,x,y,w,h):
    global d
    before=img.copy(); _scene(kind,x,y,w,h)
    region=img.crop((x,y,x+w,y+h)); img.paste(before,(0,0)); img.paste(region,(x,y)); d=ImageDraw.Draw(img)
def _scene(kind,x,y,w,h):
    skies={'vote':(255,214,140),'missile':(38,52,92),'court':(214,224,238),'tunnel':(70,58,52),'mine':(196,160,110),'btc':(250,190,60),'power':(52,64,96),'forum':(220,232,220),'tanker':(120,180,210),'sarov':(190,200,180),'waltz':(232,220,200),'qassem':(210,190,170),'hack':(30,40,50)}
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=skies.get(kind,(200,210,220)))
    cx,cy=x+w//2,y+h//2
    if kind=='vote':
        d.rectangle([cx-52,cy-6,cx+52,cy+44],fill=(255,255,255),outline=INK,width=3)
        d.rectangle([cx-52,cy-6,cx+52,cy+8],fill=RED)
        for i,c in enumerate([RED,TEAL,GOLD,(70,110,200)]): d.ellipse([cx-42+i*24,cy-38,cx-24+i*24,cy-20],fill=c,outline=INK)
        d.text((cx-20,cy+16),'VOTE',font=B(16),fill=INK)
    elif kind=='missile':
        for i in range(5): d.ellipse([x+16+i*(w//5),y+10,x+20+i*(w//5),y+14],fill=(255,255,180))
        d.polygon([(x+30,y+h-16),(cx-8,cy-30),(cx+16,cy-42),(x+52,y+h-16)],fill=(240,240,240),outline=INK)
        d.ellipse([cx+18,cy-52,cx+66,cy-6],fill=(255,140,40)); d.ellipse([cx+30,cy-42,cx+56,cy-16],fill=(255,210,80))
        d.rectangle([x+14,y+h-18,x+w-14,y+h-8],fill=(20,28,52))
    elif kind=='court':
        d.polygon([(x+18,cy-34),(cx,cy-56),(x+w-18,cy-34)],fill=(250,250,250),outline=INK)
        for i in range(5):
            px=x+28+i*((w-56)//4); d.rectangle([px,cy-28,px+14,cy+34],fill=(250,250,250),outline=INK)
        d.rectangle([x+14,cy+34,x+w-14,cy+46],fill=INK)
    elif kind=='tunnel':
        d.pieslice([cx-58,cy-48,cx+58,cy+58],180,360,fill=(28,24,22))
        d.rectangle([cx-58,cy+4,cx+58,cy+46],fill=(28,24,22))
        for i in range(4): d.ellipse([cx-36+i*20,cy+8,cx-16+i*20,cy+40],fill=(255,120+i*24,30))
        d.rectangle([cx-30,cy+30,cx+34,cy+44],fill=(90,90,96))
    elif kind=='mine':
        d.polygon([(x+8,y+h-8),(cx-30,y+16),(cx+6,y+h-8)],fill=(140,104,66))
        d.polygon([(cx-6,y+h-8),(cx+38,y+24),(x+w-8,y+h-8)],fill=(110,80,50))
        d.rectangle([cx-16,cy+8,cx+16,cy+44],fill=(40,32,26)); d.ellipse([cx-7,cy-2,cx+7,cy+12],fill=(255,210,90))
    elif kind=='btc':
        d.ellipse([cx-40,cy-40,cx+40,cy+40],fill=(247,147,26),outline=(180,100,10),width=4)
        d.text((cx-13,cy-24),'B',font=B(44),fill=(255,255,255))
        d.line([x+16,y+18,cx-44,cy+26],fill=RED,width=5); d.polygon([(cx-44,cy+34),(cx-58,cy+16),(cx-34,cy+14)],fill=RED)
    elif kind=='power':
        for i in range(3):
            px=x+26+i*((w-52)//2); d.line([px,y+h-10,px,y+18],fill=(220,225,235),width=4)
            d.line([px-16,y+26,px+16,y+26],fill=(220,225,235),width=3)
        d.polygon([(cx+6,y+12),(cx-14,cy+10),(cx+2,cy+10),(cx-10,y+h-14),(cx+20,cy-2),(cx+4,cy-2)],fill=(255,214,60))
    elif kind=='forum':
        d.ellipse([cx-46,cy-34,cx+46,cy+34],outline=TEAL,width=3)
        d.arc([cx-46,cy-34,cx+46,cy+34],0,180,fill=TEAL,width=2); d.line([cx-46,cy,cx+46,cy],fill=TEAL,width=2)
        d.line([cx,cy-34,cx,cy+34],fill=TEAL,width=2)
        d.rectangle([x+18,y+h-18,x+w-18,y+h-10],fill=TEAL)
    elif kind=='tanker':
        d.rectangle([x+10,y+h-14,x+w-10,y+h-6],fill=(60,120,170))
        d.polygon([(x+22,cy+8),(x+w-26,cy+8),(x+w-44,cy+26),(x+38,cy+26)],fill=(44,50,60))
        d.rectangle([x+w-58,cy-22,x+w-38,cy+8],fill=(240,240,240),outline=INK)
        d.ellipse([cx-6,cy-30,cx+34,cy+2],fill=(255,130,40))
    elif kind=='sarov':
        d.polygon([(cx,cy-42),(cx+38,cy+26),(cx-38,cy+26)],fill=(250,210,40),outline=INK,width=3)
        d.ellipse([cx-6,cy-4,cx+6,cy+8],fill=INK)
        for a in (90,210,330):
            r=math.radians(a); d.pieslice([cx-26,cy-18,cx+26,cy+34],a-24,a+24,fill=INK)
    elif kind=='waltz':
        d.rectangle([cx-44,cy+6,cx+44,cy+42],fill=(120,84,50))
        d.ellipse([cx-16,cy-42,cx+16,cy-10],fill=(240,200,165),outline=INK)
        d.rectangle([cx-18,cy-10,cx+18,cy+8],fill=(40,48,80))
        for i in range(3): d.line([cx-30+i*30,cy-2,cx-18+i*30,cy-22],fill=INK,width=3); d.ellipse([cx-23+i*30,cy-28,cx-13+i*30,cy-18],fill=INK)
    elif kind=='qassem':
        for i in range(6):
            px=x+22+i*((w-44)//5); d.ellipse([px,cy-6,px+16,cy+10],fill=(240,200,165),outline=INK)
            d.rectangle([px-2,cy+10,px+18,cy+40],fill=[TEAL,RED,INK][i%3])
        d.rectangle([x+16,y+12,x+w-16,y+30],fill=(255,255,255),outline=INK); d.text((cx-34,y+15),'PROTEST',font=B(13),fill=RED)
    elif kind=='hack':
        d.rectangle([cx-48,cy-32,cx+48,cy+24],fill=(16,24,32),outline=(90,220,160),width=3)
        d.text((cx-38,cy-24),'>_ ARTEX?',font=B(15),fill=(90,220,160)); d.text((cx-38,cy-2),'claim / denied',font=R(11),fill=(200,240,220))
        d.rectangle([cx-20,cy+24,cx+20,cy+32],fill=(90,100,110))
heroes=[
 (1,'GAMBIA • ELECTION','Barrow seeks a third term as 1.15M vote — with marbles','Seven candidates. Voters drop a marble for their choice in a system built to be simple and hard to spoil.','CONFIRMED',TEAL,'vote','Wire reports'),
 (2,'UKRAINE • WAR','Russian barrage hits Kyiv and Kaniv: 4 killed overnight','123 drones and 25 cruise missiles in the overnight attack. Ukraine faces all-day power cuts after grid strikes.','CONFIRMED',RED,'missile','Wire reports'),
 (3,'USA • MILITARY JUSTICE','Fort Hood: Hasan firing squad set for 1pm CST','First US military execution since 1961, scheduled — not yet carried out. Hasan killed 13 in 2009.','CONFIRMED',INK,'court','Wire reports'),
]
x=12
for n,kick,head,why,status,col,kind,src in heroes:
    w=328
    d.rounded_rectangle([x,194,x+w,452],10,fill=PAPER,outline=(205,196,175),width=2)
    scene(kind,x+10,204,w-20,104); num(x+16,214,n,col)
    d.text((x+12,314),kick,font=B(10),fill=col)
    y=text(x+12,328,head,B(17),w-24,INK,20,3)
    y=text(x+12,y+2,why,R(12),w-24,(52,56,64),15,4)
    pill(x+12,424,status,col); d.text((x+w-92,427),src,font=R(10),fill=MUT)
    x+=w+8
cards=[
 (4,'CHINA • DISASTER','Fujian tunnel truck fire kills 26','CONFIRMED','tunnel'),
 (5,'PAKISTAN • MINE','Reko Diq attack: 5 killed, ~24–30 hostages','REPORTED','mine'),
 (6,'MARKETS • CRYPTO','Bitcoin below $50k, ~$41–45k intraday','REPORTED','btc'),
 (7,'UKRAINE • ENERGY','All-day power cuts after grid strikes','CONFIRMED','power'),
 (8,'QATAR • DIPLOMACY','Doha Forum opens amid Iran/US stalemate','REPORTED','forum'),
 (9,'GULF • SHIPPING','Tankers hit / on fire off Fujairah, UAE','REPORTED','tanker'),
 (10,'RUSSIA • EXPLOSION','Sarov explosion: 5 dead, radiation normal','REPORTED','sarov'),
 (11,'USA • WHITE HOUSE','Waltz named White House press secretary','REPORTED','waltz'),
 (12,'LEBANON • POLITICS','Hezbollah’s Qassem launches protest campaign','REPORTED','qassem'),
 (13,'CYBER • CLAIM','China-linked hackers: Artex claim, China denies','CLAIM',(178,110,10),'hack'),
]
for i,c in enumerate(cards):
    n,kick,head,status=c[0],c[1],c[2],c[3]
    kind=c[-1]; col=c[4] if len(c)==6 else TEAL
    cx0=12+(i%5)*202; cy0=460+(i//5)*138; w=194
    d.rounded_rectangle([cx0,cy0,cx0+w,cy0+130],9,fill=PAPER,outline=(205,196,175))
    scene(kind,cx0+8,cy0+8,w-16,52); num(cx0+12,cy0+12,n,col)
    d.text((cx0+10,cy0+64),kick,font=B(8),fill=col)
    text(cx0+10,cy0+75,head,B(11),w-20,INK,13,3)
    d.text((cx0+10,cy0+114),status,font=B(8),fill=col)
# bottom: dark map panel left (luminance anchor), ALSO right
d.rounded_rectangle([12,744,500,936],10,fill=(18,34,52))
d.text((24,752),'WHERE IT HAPPENED',font=B(13),fill=(255,214,120))
# crude continents
land=(86,140,110)
for poly in [[(40,800),(120,782),(150,812),(118,852),(76,848),(52,828)],[(118,856),(146,856),(138,906),(112,888)],[(228,798),(300,786),(330,806),(306,836),(252,832),(232,818)],[(238,838),(292,838),(282,892),(252,888)],[(332,790),(452,786),(470,822),(420,842),(352,830)],[(408,862),(462,858),(470,888),(424,894)]]:
    d.polygon(poly,fill=land)
pins=[(1,224,856),(2,282,806),(3,96,826),(4,438,826),(5,368,832),(8,330,842),(9,344,846),(10,306,792),(12,300,830),(13,452,812)]
for n,px,py in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=RED,outline=(255,255,255),width=2)
    s=str(n); d.text((px-d.textlength(s,font=B(10))/2,py-6),s,font=B(10),fill=(255,255,255))
d.text((24,912),'Pins match story numbers above.',font=R(11),fill=(200,220,235))
d.rounded_rectangle([508,744,1012,936],10,fill=(255,252,244),outline=(205,196,175),width=2)
d.text((520,752),'ALSO TODAY — MORE OF THE DAY',font=B(13),fill=TEAL)
also=[
 '14  Bolton: 6 months prison (4 Dec final)','15  Waltz pick reported at White House',
 '16  Qassem protest campaign reported','17  Artex hack claim; China denies it',
 '18  US jobs −6,000 in Nov (4 Dec final)','19  Tunisia migrants: 23 dead (4 Dec)',
 '20  Kaniv dam hit / traffic closed — CLAIM','21  Hormuz jet cause disputed — CLAIM',
 '22  Farasan pier hit, limited damage','23  Reko Diq: 950+ people secured',
 '24  Bitcoin fears: quantum / AI encryption','25  Araghchi at Doha; stalemate holds',
 '26  Sarov radiation reported normal','27  Gambia: marbles, 7 candidates',
 '28  Missile downed over Riyadh, 3rd night','29  F-16 down off Oman; pilot rescued',
]
for i,t in enumerate(also):
    cx0=520+(i%2)*248; cy0=776+(i//2)*19
    text(cx0,cy0,t,R(11),242,INK,13,1)
# date check + footer
d.rectangle([0,944,W,1024],fill=TEAL)
d.text((16,950),'DATE CHECK',font=B(13),fill=(255,214,120))
d.text((16,970),'Bolton sentence, US jobs −6,000 and Tunisia 23 dead are 4 Dec finals — kept out of the 5 Dec leads.',font=R(12),fill=(255,255,255))
d.text((16,990),'Hormuz cause and Kaniv dam are CLAIM. Fort Hood execution was scheduled for 1pm CST, not reported done.',font=R(12),fill=(255,255,255))
d.text((760,950),'CONFIRMED = verified',font=B(11),fill=(255,255,255))
d.text((760,970),'REPORTED = wire reports',font=B(11),fill=(255,214,120))
d.text((760,990),'CLAIM = disputed',font=B(11),fill=(255,170,150))
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out); print(out,img.size)
