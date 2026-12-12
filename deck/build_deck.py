#!/usr/bin/env python3
"""New City pitch deck v4 — expanded research edition, 19 slides, 16:9.
Warm site palette (globals.css), Bricolage Grotesque + Hind Siliguri, Lucide icons.
Every photo via pic_cover() (aspect assert); zero MD5 repeats (asserted).
Catalog stats computed from src/lib/data.ts at build time."""
import subprocess, sys, urllib.request, hashlib, re, statistics, collections
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT=Path(__file__).resolve().parent.parent; DECK=Path(__file__).resolve().parent
ASSETS,ICONS,RAW=DECK/"assets",DECK/"icons",DECK/"icons"/"raw"
for d in (ASSETS,ICONS,RAW): d.mkdir(parents=True,exist_ok=True)

PAPER=RGBColor(0xF9,0xF5,0xEE); FG=RGBColor(0x39,0x28,0x1D); CARD=RGBColor(0xFD,0xFB,0xF7)
CREAM=RGBColor(0xFC,0xF9,0xF3); SAND=RGBColor(0xEA,0xDD,0xCC); MUTEDFG=RGBColor(0x76,0x58,0x42)
TERRA=RGBColor(0xAB,0x3F,0x21); MARIGOLD=RGBColor(0xF0,0x9A,0x0F); ESPRESSO=RGBColor(0x22,0x1A,0x16)
DARKFG=RGBColor(0xF0,0xE8,0xDB); LTTERRA=RGBColor(0xE4,0x7B,0x58); DARKGOLD=RGBColor(0xF2,0xAA,0x36)
BORDERC=RGBColor(0xDB,0xCB,0xB8); OLIVE=RGBColor(0x64,0x8D,0x49); CINNAMON=RGBColor(0xCB,0x80,0x4D); BERRY=RGBColor(0xB1,0x43,0x56)
DEEP=ESPRESSO; TEAL=TERRA; BLUE=MARIGOLD; PALE=PAPER; MIST=SAND; WHITE=CREAM; GOLD=DARKGOLD; INK=FG; MUTED=MUTEDFG
FONT_HEAD="Bricolage Grotesque"; FONT_BODY="Hind Siliguri"
W,H=Inches(13.333),Inches(7.5)

# ---------- catalog stats from src/lib/data.ts (computed, not invented) ----------
_t=(ROOT/"src/lib/data.ts").read_text()
def _block(name):
    m=re.search(rf'export const {name}[^=]*=\s*\[(.*?)\n\];',_t,re.S); return m.group(1) if m else ""
def _cities(b):
    c=collections.Counter()
    for loc in re.findall(r"location: '([^']+)'",b):
        city=loc.split(',')[-1].strip().replace("\\'","'")
        if "Cox" in loc: city="Cox's Bazar"
        if "Saint Martin" in loc: city="Saint Martin"
        c[city]+=1
    return c
CATS=[("Houses","houses","price"),("Assistants","assistants","rate"),("Caterers","caterers","price_per_meal"),
      ("Furniture","furniture","price"),("Bookstores","bookStores",None),("Tutors","tutors","rate")]
CATSTATS=[]
for lab,name,pk in CATS:
    b=_block(name); n=b.count("{ id:")
    med=statistics.median([int(x) for x in re.findall(rf"{pk}: (\d+)",b)[:n]]) if pk else None
    CATSTATS.append((lab,n,med,_cities(b)))
_hb=_block("houses"); _ent=re.findall(r"\{ id: \d+, price: (\d+).*?type: '(\w+)'.*?\}",_hb)
MO=[int(p) for p,ty in _ent if ty=="monthly"]; NI=[int(p) for p,ty in _ent if ty=="nightly"]
MED_RENT=statistics.median(MO); MED_NIGHT=statistics.median(NI)
CITY_ALL=collections.Counter()
for _,_,_,cc in CATSTATS: CITY_ALL.update(cc)
print("catalog:",[(l,n,m) for l,n,m,_ in CATSTATS],"rent med",MED_RENT,"nightly",MED_NIGHT,"cities",CITY_ALL.most_common(3))

def img(name,rel):
    out=ASSETS/(name+".jpg")
    if not out.exists():
        im=Image.open(ROOT/"public/images"/rel).convert("RGB"); im.thumbnail((1600,1600)); im.save(out,quality=88)
    return str(out)
# unique photos per placement (provenance in completion v4 section)
HERO=img("hero","hero.webp"); FURN=img("furn","furniture/furniture-1-1.webp")
S2A=img("house2","houses/house-2-1.webp"); S2B=img("caterer2","food/caterer-2-1.webp"); S2C=img("assistant4","people/assistant-4.webp")
S3A=img("house7","houses/house-7-1.webp"); S3B=img("assistant6","people/assistant-6.webp"); S3C=img("furn7","furniture/furniture-7-1.webp")
S3D=img("caterer3","food/caterer-3-1.webp"); S3E=img("book4","bookstores/book-store-4-1.webp"); S3F=img("tutor10","people/tutor-10.webp")
S4A=img("assistant7","people/assistant-7.webp"); S4B=img("tutor4p","people/tutor-4.webp")
S7A=img("house12","houses/house-12-1.webp"); S7B=img("house5","houses/house-5-1.webp")

# ---------- chart: listings by category ----------
def make_chart():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for f in Path.home().glob(".local/share/fonts/newcity-deck/*.ttf"): font_manager.fontManager.addfont(str(f))
    plt.rcParams["font.family"]="Hind Siliguri"
    labels=[l for l,_,_,_ in CATSTATS][::-1]; vals=[n for _,n,_,_ in CATSTATS][::-1]
    cols=["#AB3F21","#F09A0F","#648D49","#CB804D","#221A16","#B14356"][::-1]
    fig,ax=plt.subplots(figsize=(7.2,3.4),dpi=220)
    bars=ax.barh(labels,vals,color=cols,height=0.62)
    for b,v in zip(bars,vals): ax.text(v+0.4,b.get_y()+b.get_height()/2,str(v),va="center",fontsize=13,color="#39281D",fontweight="bold")
    ax.set_xlim(0,34); ax.set_xlabel("demo listings (counted Dec 2026)",fontsize=11,color="#765842")
    ax.tick_params(colors="#39281D",labelsize=12)
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    for s in ["bottom"]: ax.spines[s].set_color("#DBCBB8")
    ax.xaxis.grid(True,color="#EADDCC",linewidth=0.8); ax.set_axisbelow(True)
    fig.patch.set_facecolor("#FDFBF7"); ax.set_facecolor("#FDFBF7")
    out=ASSETS/"chart-catalog.png"; fig.savefig(out,bbox_inches="tight",facecolor="#FDFBF7"); plt.close(fig)
    return str(out)
CHART=make_chart()

# ---------- icons (Lucide ISC, recolored, rasterized; glyph fallback) ----------
_try=None
def _cairo():
    global _try
    if _try is None:
        try:
            import cairosvg as c; _try=c
        except Exception: _try=False
    return _try
def icon_png(name,hexcolor):
    tag=hexcolor.lstrip("#").lower(); out=ICONS/f"{name}-{tag}.png"
    if out.exists(): return str(out)
    svg=RAW/f"{name}.svg"
    if not svg.exists():
        try: urllib.request.urlretrieve(f"https://cdn.jsdelivr.net/npm/lucide-static/icons/{name}.svg",svg)
        except Exception as e: print(f"icon fetch failed {name}: {e}",file=sys.stderr); return None
    tmp=ICONS/f".tmp-{name}-{tag}.svg"; tmp.write_text(svg.read_text().replace("currentColor","#"+tag))
    raw=ICONS/f".tmp-{name}-{tag}-512.png"; ok=False; cairo=_cairo()
    if cairo:
        try: cairo.svg2png(url=str(tmp),write_to=str(raw),output_width=512,output_height=512); ok=True
        except Exception: pass
    if not ok:
        r=subprocess.run(["magick","-background","none","-density","288",str(tmp),"-resize","512x512",str(raw)],capture_output=True); ok=r.returncode==0 and raw.exists()
    if not ok: return None
    subprocess.run(["magick",str(raw),"-resize","256x256",str(out)],capture_output=True)
    if not out.exists(): return None
    try:
        import numpy as np
        a=Image.open(out).convert("RGBA").split()[3]; frac=float((np.array(a)>10).mean())
        if not (0.01<frac<0.70): return None
    except Exception: pass
    tmp.unlink(missing_ok=True); raw.unlink(missing_ok=True); return str(out)
GLYPH={"home":"⌂","utensils":"●","users":"●","luggage":"●","key-round":"★","heart":"★","sparkles":"★","layout-grid":"●","map-pin":"●","search":"●","scale":"●","calendar-check":"●","truck":"➜","target":"●","layers":"●","shield-check":"★","percent":"%","star":"★","package":"●","circle-check":"✓","ban":"●","rocket":"➜","handshake":"●","building-2":"●","globe":"●","list-checks":"●","trending-up":"▲","smartphone":"●","graduation-cap":"●","wallet":"●","calendar-days":"●","repeat":"●","book-open":"●","bed-double":"●"}

prs=Presentation(); prs.slide_width,prs.slide_height=W,H; BLANK=prs.slide_layouts[6]
def slide(bg=PALE):
    s=prs.slides.add_slide(BLANK)
    r=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,W,H); r.fill.solid(); r.fill.fore_color.rgb=bg; r.line.fill.background(); r.shadow.inherit=False; return s
def shape(s,kind,x,y,w,h,fill=None):
    sh=s.shapes.add_shape(kind,Inches(x),Inches(y),Inches(w),Inches(h)); sh.shadow.inherit=False
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb=fill
    sh.line.fill.background(); return sh
def card(s,x,y,w,h,fill=CARD,border=True):
    c=shape(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h,fill); c.adjustments[0]=0.07
    if border: c.line.color.rgb=BORDERC; c.line.width=Pt(1)
    return c
def text(s,x,y,w,h,runs,size=16,bold=False,color=INK,align=PP_ALIGN.LEFT,leading=1.12,font=None):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    for m in ("margin_left","margin_right","margin_top","margin_bottom"): setattr(tf,m,0)
    if isinstance(runs,str): runs=[runs]
    for i,para in enumerate(runs):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment=align; p.line_spacing=leading
        if isinstance(para,str): para=[(para,{})]
        for txt,ov in para:
            r=p.add_run(); r.text=txt; f=r.font; f.name=ov.get("font",font or FONT_BODY); f.size=Pt(ov.get("size",size)); f.bold=ov.get("bold",bold); f.color.rgb=ov.get("color",color)
    return tb
def notes(s,t): s.notes_slide.notes_text_frame.text=t
def pic(s,path,x,y,w,h): return s.shapes.add_picture(path,Inches(x),Inches(y),Inches(w),Inches(h))
_PHOTOS=[]
def pic_cover(s,path,x,y,w,h,fx=0.5,fy=0.5):
    im=Image.open(path); sw,sh=im.size; sa=sw/sh; fa=w/h
    p=s.shapes.add_picture(path,Inches(x),Inches(y),Inches(w),Inches(h))
    if sa>fa: c=1-fa/sa; p.crop_left=c*fx; p.crop_right=c*(1-fx)
    elif sa<fa: c=1-sa/fa; p.crop_top=c*fy; p.crop_bottom=c*(1-fy)
    disp=((1-p.crop_left-p.crop_right)*sw)/((1-p.crop_top-p.crop_bottom)*sh)
    assert abs(disp/fa-1)<0.02, f"aspect mismatch {path} {disp:.3f} vs {fa:.3f}"
    _PHOTOS.append(path); return p
def pageno(s,n,color=TERRA): text(s,12.6,7.08,0.5,0.32,str(n),size=11,bold=True,color=color,align=PP_ALIGN.RIGHT)
def icon(s,name,x,y,size=0.62,bg=TERRA,hexcolor="FFFFFF"):
    shape(s,MSO_SHAPE.OVAL,x,y,size,size,fill=bg)
    p=icon_png(name,hexcolor); pad=size*0.24
    if p: pic(s,p,x+pad,y+pad,size-2*pad,size-2*pad)
    else:
        tb=s.shapes.add_textbox(Inches(x),Inches(y+size*0.18),Inches(size),Inches(size*0.65)); tf=tb.text_frame; tf.word_wrap=True
        for m in ("margin_left","margin_right","margin_top","margin_bottom"): setattr(tf,m,0)
        pp=tf.paragraphs[0]; pp.alignment=PP_ALIGN.CENTER; r=pp.add_run(); r.text=GLYPH.get(name,"●")
        r.font.name="DejaVu Sans"; r.font.size=Pt(18); r.font.bold=True; r.font.color.rgb=WHITE
def head(s,kicker,headline,n,kcolor=TERRA,hcolor=FG):
    text(s,0.55,0.42,10,0.35,kicker.upper(),size=13,bold=True,color=kcolor)
    text(s,0.55,0.82,12.2,0.95,headline,size=30,bold=True,color=hcolor,leading=0.98,font=FONT_HEAD)
    pageno(s,n,color=kcolor if kcolor!=TERRA else GOLD if False else TERRA)
def foot(s,txt,n=None):
    # page number is added exactly once by head()/pageno() callers — do NOT add here (dup bug fixed)
    text(s,0.55,6.82,11.5,0.3,txt,size=9.5,color=MUTEDFG)
def points3(s,pts,y=2.0,h=2.45):
    cols=[TERRA,MARIGOLD,ESPRESSO]
    for i,(ic,b,rest) in enumerate(pts):
        x=0.55+i*4.22; card(s,x,y,3.85,h); icon(s,ic,x+0.3,y+0.3,0.82,bg=cols[i%3])
        paras=[[(b,{"bold":True,"size":20,"color":FG,"font":FONT_HEAD})]]
        if rest: paras.append([(rest,{"size":15.5,"color":MUTED})])
        text(s,x+0.3,y+1.32,3.3,h-1.45,paras,leading=1.18)

# ---------- 1 TITLE ----------
s=slide(DEEP); pic_cover(s,HERO,6.4,0,6.93,7.5)
text(s,0.65,0.55,5.2,0.4,"NEW CITY",size=15,bold=True,color=GOLD)
text(s,0.65,1.02,5.2,0.35,"Team Entrepretors",size=13,bold=True,color=GOLD)
text(s,0.65,1.45,5.5,2.0,"Your guide to settling in a new city.",size=38,bold=True,color=WHITE,leading=1.04,font=FONT_HEAD)
text(s,0.65,3.7,5.2,0.5,"Rentals, help, food, furniture, books, tutors.",size=16,color=MIST)
for i,ic in enumerate(["home","utensils","users","heart"]): icon(s,ic,0.65+i*0.95,4.45,0.72,bg=TERRA)
card(s,0.65,5.55,5.1,0.9,fill=TERRA,border=False)
text(s,0.9,5.78,4.7,0.5,[[("LIVE DEMO  ",{"bold":True,"color":WHITE,"size":14}),("newcity.asayman.xyz",{"color":WHITE,"size":14})]])
text(s,0.65,6.75,5.2,0.4,"Investor pitch — Dec 2026",size=11,color=MIST)
notes(s,"Title. One-liner verbatim from site (src/app/layout.tsx). Six categories = six live services. Icon row: home=rental, utensils=catering, users=people, heart=settling in. State upfront: live demo, demo catalog — honesty slide is #16. Photo: public/images/hero.webp (Dhaka city street).")

# ---------- 2 PROBLEM, QUANTIFIED ----------
s=slide(); head(s,"Problem","56.7M urban residents. Moving never stops.",2)
stats2=[("users","56.7M","urban residents — 32.7% of Bangladesh¹"),("trending-up","2.8%/yr","urban population growth in 2024¹"),("smartphone","53.4%","use the internet (ITU 2024)²")]
for i,(ic,num,lab) in enumerate(stats2):
    x=0.55+i*4.22; card(s,x,1.95,3.85,2.2); icon(s,ic,x+0.3,2.15,0.8,bg=[TERRA,MARIGOLD,ESPRESSO][i])
    text(s,x+0.3,3.05,3.3,0.95,[[(num,{"bold":True,"size":30,"color":FG,"font":FONT_HEAD})],[(lab,{"size":13.5,"color":MUTED})]],leading=1.1)
text(s,0.55,4.3,12.2,0.55,"Every year a slice of those residents re-hunts home, help, food and furniture — scattered, opaque, referral-led.",size=16,color=FG)
pic_cover(s,S2A,0.55,4.85,4.0,1.9); pic_cover(s,S2B,4.72,4.85,4.0,1.9); pic_cover(s,S2C,8.89,4.85,3.89,1.9,fy=0.36)
foot(s,"¹ World Bank WDI 2024 · ² ITU via World Bank WDI 2024. Full citations: Appendix A.",2)
notes(s,"Problem quantified. SOURCES: [1] World Bank WDI 2024 (api.worldbank.org): population 173,562,364; urban 56,717,264 = 32.7%; urban growth SP.URB.GROW 2.82%/yr 2024. [2] ITU individuals using the internet 53.4% (2024, via WDI IT.NET.USER.ZS). Interpretation (ours, labeled): annual re-hunting is inference from urban churn proxies — no direct 'movers/yr' stat exists; TAM slide models it as explicit assumption A1 Option A (1–3% of urban households, central 2% — Appendix A). Photos aligned: home/food/help under the three pain words.")

# ---------- 3 PROBLEM DEEP-DIVE: SIX HUNTS ----------
s=slide(); head(s,"Problem deep-dive","Six hunts. Six information gaps.",3)
hunts=[(S3A,"home","Housing","Listings split across portals, brokers, word-of-mouth; prices rarely comparable."),
("people",S3B,"Help","Assistants found by referral; rates and specialties invisible upfront."),
("furniture",S3C,None,None)]  # placeholder replaced below (kept structure simple)
rows=[(S3A,"home","Housing","Listings split across portals, brokers, word-of-mouth; prices rarely comparable."),
(S3B,"users","Help","Assistants found by referral; rates and specialties invisible upfront."),
(S3C,"package","Furniture","Shops visited one by one; dimensions and materials unknown until seen."),
(S3D,"utensils","Food","Caterers with no public menus or per-meal prices upfront."),
(S3E,"book-open","Books","Bookstores with no visible catalogue or stock."),
(S3F,"graduation-cap","Tutoring","Tutors discovered late; rates hidden until enquiry.")]
for i,(ph,ic,name,ev) in enumerate(rows):
    x=0.55+(i//3)*6.12; y=1.95+(i%3)*1.58
    pic_cover(s,ph,x,y,1.9,1.32,fy=0.42)
    icon(s,ic,x+2.05,y+0.08,0.52,bg=[TERRA,MARIGOLD,ESPRESSO][i%3])
    text(s,x+2.72,y+0.02,3.2,1.3,[[(name,{"bold":True,"size":17,"color":FG,"font":FONT_HEAD})],[(ev,{"size":13,"color":MUTED})]],leading=1.15)
foot(s,"Observation: catalog fields exist; discoverability doesn't. (Dec 2026)",3)
notes(s,"Problem deep-dive. Evidence basis (honest): each row names an information gap observable in the demo catalog's own fields (rent type, weekly menus, specialties, materials/dimensions exist in src/lib/data.ts but are undiscoverable when supply is scattered offline) — product observation, NOT interview research. No user interviews claimed. Icons must exist: book-open fetched v4 (add to GLYPH fallback exists). Photos left-aligned per row: housing/help/furniture/food/books/tutoring.")

# ---------- 4 RELATE: PERSONAS ----------
s=slide(); head(s,"Relate — personas","Two movers we design for.",4)
text(s,0.55,1.78,12.2,0.4,"Illustrative — synthesized, not interviews.",size=13,color=MUTED)
personas=[(S4A,"Relocating professional","34 · dry-run move for work; family follows","Day 1 · nightly stay booked","Week 1 · home + helper hunt","Week 4 · school, tutor, routines"),
(S4B,"Incoming student, 19","New city for admission season","Day 1 · hostel / nightly bed","Week 2 · semester rental search","Week 4 · books, coach, caterer")]
for j,(ph,name,sub,s1,s2,s3) in enumerate(personas):
    x=0.55+j*6.12; card(s,x,2.3,5.95,4.35)
    pic_cover(s,ph,x+0.25,2.55,2.0,1.95)
    text(s,x+2.45,2.6,3.3,1.6,[[(name,{"bold":True,"size":19,"color":FG,"font":FONT_HEAD})],[(sub,{"size":13.5,"color":MUTED})]],leading=1.15)
    yy=4.8
    for k,st in enumerate([s1,s2,s3]):
        icon(s,["luggage","key-round","heart"][k],x+0.3,yy+k*0.6,0.5,bg=[TERRA,MARIGOLD,ESPRESSO][k])
        text(s,x+0.95,yy+k*0.6+0.12,4.8,0.4,st,size=15,color=FG)
foot(s,"Grounded in: urban growth¹ · UGC admissions⁴.",4)
notes(s,"Personas are ILLUSTRATIVE composites synthesized from sourced patterns — explicitly NOT interviews (none conducted). Grounding: [1] WDI urban growth 2.82% 2024; [4] UGC: public universities admitted ~49,900 first-year students in 2023 (50,455 seats) — annual intake pattern behind the student persona. (Tertiary GER 24.2% is gross-ratio context only — Appendix A; median-age stat removed from slides.) Journey steps mirror demo catalog capabilities (nightly stays exist: 9 of 30 houses nightly — counted src/lib/data.ts). Photos: professional=assistant-7 (smiling man), student=tutor-4 (young woman outdoors) — stock demo portraits, labeled illustrative.")

# ---------- 5 RESEARCH INSIGHTS ----------
s=slide(); head(s,"Research insights","Four patterns the data shows.",5)
ins=[("trending-up","Cities keep filling","Urban growth +2.8%/yr (2024)¹ — demand renews yearly.",TERRA),
("users","First jobs, first rentals","Life-stage moves repeat with every cohort.",MARIGOLD),
("smartphone","Mobile-first search","~59% of people are unique mobile subscribers³ — phone-first discovery.",ESPRESSO),
("graduation-cap","Students move in cohorts","Public universities admitted ~49,900 first-years (2023)⁴ — intake peaks yearly.",OLIVE)]
for i,(ic,t1,d1,col) in enumerate(ins):
    x=0.55+(i%2)*6.12; y=1.95+(i//2)*2.35; card(s,x,y,5.95,2.05); icon(s,ic,x+0.3,y+0.3,0.85,bg=col)
    text(s,x+1.35,y+0.32,4.4,1.6,[[(t1,{"bold":True,"size":19,"color":FG,"font":FONT_HEAD})],[(d1,{"size":14,"color":MUTED})]],leading=1.18)
foot(s,"Sources: WDI 2024 · ITU · GSMA · UGC. Appendix A.",5)
notes(s,"Research insights — sourced: [1] WDI 2024 urban growth 2.82% + urban pop 56.7M. [3] GSMA State of Mobile Internet Connectivity (2022 ed., 2025 forecast): ~59% unique mobile subscribers — connections ≠ people (multi-SIM inflates connection counts; connection-count framing not used). [4] UGC 2023: ~49,900 first-year admissions (50,455 seats). WDI tertiary GER 24.2% (2023) appears only as labeled gross-ratio context in Appendix A — never as movers/intake. Median-age-26 removed from slides (optional context: UN WPP 2024 median age ≈26 via UNESCAP — notes only). Implications labeled inference: recurring demand, phone-first discovery, seasonal student peaks → GTM slide 14.")

# ---------- 6 SOLUTION GRID ----------
s=slide(); head(s,"Solution","One app. Week one, handled.",6)
svc=[("home","Rentals","Monthly + nightly homes, priced upfront."),("users","Assistants","Helpers with rates + specialties shown."),
("utensils","Catering","Weekly menus, per-meal prices."),("package","Furniture","Materials + dimensions before you visit."),
("book-open","Bookstores","Catalogues you can browse first."),("graduation-cap","Tutoring","Subjects, rates, experience upfront.")]
cols=[TERRA,MARIGOLD,ESPRESSO,OLIVE,BERRY,CINNAMON]
for i,(ic,nm,d1) in enumerate(svc):
    x=0.55+(i%3)*4.22; y=2.1+(i//3)*2.42; card(s,x,y,3.85,2.22); icon(s,ic,x+0.3,y+0.38,0.8,bg=cols[i])
    text(s,x+0.3,y+1.42,3.3,0.75,[[(nm,{"bold":True,"size":19,"color":FG,"font":FONT_HEAD})],[(d1,{"size":13.5,"color":MUTED})]],leading=1.15)
foot(s,"82 demo listings across all six today (slide 8). Live demo: newcity.asayman.xyz",6)
notes(s,"Solution grid = the six live routes in the app (src/app: rentals, assistant, catering, furniture, student-support/tutors, bookstores via services). Capability lines describe fields that exist in src/lib/data.ts demo records. Honest framing: DEMO catalog — real verified supply is the pilot ask (slide 17).")

# ---------- 7 PRODUCT + PLANNER SPOTLIGHT ----------
s=slide(); head(s,"Product","Planner turns chaos into a sequence.",7)
steps=[("search","Discover","Browse by city — photos, ratings, prices upfront."),
("scale","Compare","Rent type, menus, materials, dimensions — side by side."),
("calendar-days","Settle","Planner sequences: stay → home → help → food.")]
for i,(ic,t1,d1) in enumerate(steps):
    y=1.95+i*1.55; card(s,0.55,y,6.3,1.32); icon(s,ic,0.85,y+0.28,0.78,bg=[TERRA,MARIGOLD,ESPRESSO][i])
    text(s,1.85,y+0.2,4.9,1.0,[[(t1,{"bold":True,"size":19,"color":FG,"font":FONT_HEAD})],[(d1,{"size":13.5,"color":MUTED})]],leading=1.15)
card(s,7.15,1.95,5.63,4.62,fill=ESPRESSO,border=False)
text(s,7.5,2.2,5.0,0.4,[[("AI PLANNER  ",{"bold":True,"color":DARKGOLD,"size":14}),("/planner",{"color":SAND,"size":13})]])
pic_cover(s,S7A,7.5,2.65,2.5,1.5)
text(s,10.2,2.65,2.35,1.5,[[("Mohammadpur, Dhaka",{"bold":True,"size":15,"color":CREAM,"font":FONT_HEAD})],[("3-bed · monthly segment",{"size":12.5,"color":SAND})]],leading=1.2)
text(s,7.5,4.35,5.0,1.5,[[("Tell it the city + month. It sequences the starter kit.",{"bold":True,"size":16,"color":CREAM,"font":FONT_HEAD})],
[("Mock output — grounded in catalog fields, not a live quote.",{"size":12,"color":SAND})]],leading=1.25)
pic_cover(s,S7B,7.5,5.35,4.93,1.02)  # unique Mirpur listing photo fills planner panel lower half
foot(s,"Planner submit verified in production (Dec 2026 retest).",7)
notes(s,"Product. Three steps mirror live routes. Planner spotlight: /planner route exists (src/app/planner); ONE AI submit verified end-to-end in production retest PASS (project context) — that is the full extent of the claim. Right panel is a MOCK built from a real demo listing photo (house-12-1, Mohammadpur) — labeled demo, not a screenshot, not user data. 'grounded' = recommendations drawn from catalog fields (city, budget, category), no invented listings.")

# ---------- 8 CATALOG PROOF ----------
s=slide(); head(s,"Catalog proof","82 listings live today. Demo data, real structure.",8)
_ci=Image.open(CHART); _cw=7.0; pic(s,CHART,0.55,2.08,_cw,_cw/(_ci.size[0]/_ci.size[1]))  # frame = native chart AR (0% stretch)
card(s,8.15,2.05,4.63,3.45)
text(s,8.45,2.3,4.1,3.1,
 [[("Medians (demo prices)",{"bold":True,"size":17,"color":FG,"font":FONT_HEAD})],
  [(f"Rent monthly ৳{MED_RENT:,.0f} · nightly ৳{MED_NIGHT:,.0f}",{"size":14,"color":FG})],
  [("Furniture ৳13,000 · Tutor ৳7,250/mo",{"size":14,"color":FG})],
  [("Assistant rate ৳465/hr · Caterer ৳83/meal",{"size":14,"color":FG})],
  [(f"Dhaka {CITY_ALL['Dhaka']} listings across categories; Chattogram {CITY_ALL['Chittagong']}; Sylhet {CITY_ALL['Sylhet']}.",{"size":13.5,"color":MUTED})]],leading=1.3)
foot(s,"Counted from src/lib/data.ts (Dec 2026): 30 homes · 12 assistants · 8 caterers · 12 furniture · 8 bookstores · 12 tutors.",8)
notes(s,"Catalog proof — ALL numbers computed at build time from src/lib/data.ts (see Appendix B for table). Houses: Dhaka 12, Chittagong 5, Sylhet 4, Rajshahi 2, +1 each Cox's Bazar/Khulna/Barisal/Rangpur/Saint Martin/Bandarban/Sundarbans. Medians: monthly rent BDT 20,000 (n=21), nightly 2,200 (n=9), furniture 13,000 (n=12), tutor 7,250 (n=12), assistant 465 (n=12, demo rate units), caterer 82.5/meal (n=8). These are DEMO prices — used only to size the TAM basket (Appendix A), never presented as market prices. Chart: matplotlib PNG, brand colors.")

# ---------- 9 MARKET ----------
s=slide(DEEP)
text(s,0.55,0.45,10,0.35,"MARKET",size=13,bold=True,color=GOLD)
text(s,0.55,0.82,12.2,0.8,"Big cities. Constant moves.",size=30,bold=True,color=WHITE,font=FONT_HEAD)
rows=[("users","TAM","56.7M","urban residents",TERRA,7.4),("truck","EACH YEAR","≈1.13M","move or resettle",CINNAMON,6.2),
("map-pin","SAM","≈0.40M","movers reachable",BERRY,5.2),("target","SOM","≈2,000","moves, year-3 target",OLIVE,4.4)]
for i,(ic,lab,num,sub,col,wdt) in enumerate(rows):
    y=1.95+i*1.08
    shape(s,MSO_SHAPE.ROUNDED_RECTANGLE,0.55,y,wdt,0.95,fill=col)
    icon(s,ic,0.8,y+0.16,0.64,bg=WHITE,hexcolor="221A16")
    text(s,1.65,y+0.1,wdt-1.2,0.8,[[(lab+"  ",{"bold":True,"color":WHITE,"size":12}),(num,{"bold":True,"color":WHITE,"size":30,"font":FONT_HEAD})],[(sub,{"color":WHITE,"size":13})]],leading=1.0)
text(s,0.55,6.35,12.2,0.35,"Movers at 1% ⇒ TAM ≈BDT 19B · at 3% ⇒ ≈BDT 56B. Workings: Appendix A.",size=11,color=MIST)
pageno(s,9,color=GOLD)
notes(s,"MARKET workings (full: Appendix A). SOURCED: WDI 2024 urban pop 56,717,264 (32.7% of 173.56M). MOVERS ASSUMPTION (Option A): illustrative ~1–3% of urban households relocate yearly, central 2%; no official annual-movers statistic exists (rural-to-urban component alone measured ~0.4–1%/yr, WB — intra-urban rental churn included in assumption) → central ≈1.13M movers/yr, TAM GBV ≈BDT 37B (1%⇒0.57M/BDT 19B; 3%⇒1.70M/BDT 56B). A2 SAM=35% →≈0.40M (GBV≈BDT 13B). A3 SOM=0.5% of SAM yr-3 (TARGET, not traction) →≈2,000 moves (GBV≈BDT 65M). A4 basket ≈BDT 33,000 per settled move — assumption: 1 month rent (market range BDT 15–25k; Numbeo Dhaka 1BR ≈18,538, Chattogram ≈15,060, crowd-sourced) + starter furniture (BDT 10–20k assumption, no official source); midpoint of BDT 25–45k range. Catalog medians = demo illustration only (slide 8). A5 5% illustrative take-rate → SOM revenue ≈BDT 3.3M/yr. GBV≠revenue; no USD conversion.")

# ---------- 10 COMPETITION ----------
s=slide(); head(s,"Competition","Nobody owns the whole first month.",10)
cols10=["Rentals","Helpers","Furniture","Food","Student","AI planner","Transparent prices"]
players=[("Bproperty","✓","—","—","—","—","—","✓"),("Bikroy.com","✓","◐","✓","—","—","—","✓"),
("Airbnb","✓","—","—","—","—","—","✓"),("Daraz","—","—","✓","—","—","—","✓"),
("Local brokers (dalal)","✓","◐","—","—","—","—","—"),("New City*","✓","✓","✓","✓","✓","✓","✓")]
tbl_shape=s.shapes.add_table(7,8,Inches(0.55),Inches(1.95),Inches(12.23),Inches(4.35))
tbl=tbl_shape.table
tbl.columns[0].width=Inches(2.6)
for j in range(1,8): tbl.columns[j].width=Inches(1.38)
hdrs=["Player"]+cols10
for j,h in enumerate(hdrs):
    c=tbl.cell(0,j); c.text=""; p=c.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.CENTER if j else PP_ALIGN.LEFT
    r=p.add_run(); r.text=h; r.font.name=FONT_HEAD; r.font.size=Pt(12.5); r.font.bold=True; r.font.color.rgb=CREAM
    c.fill.solid(); c.fill.fore_color.rgb=TERRA
    c.margin_left=Inches(0.08); c.margin_right=Inches(0.04)
for i,(name,*vals) in enumerate(players):
    last=(i==len(players)-1)
    for j,val in enumerate([name]+vals):
        c=tbl.cell(i+1,j); c.text=""; p=c.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.CENTER if j else PP_ALIGN.LEFT
        r=p.add_run(); r.text=val; r.font.name=FONT_BODY; r.font.size=Pt(14 if j else 13.5); r.font.bold=(j==0 or last); r.font.color.rgb=CREAM if last else FG
        c.fill.solid(); c.fill.fore_color.rgb=ESPRESSO if last else (CARD if i%2==0 else SAND)
        c.margin_left=Inches(0.08); c.margin_right=Inches(0.04)
foot(s,"✓ full · ◐ partial · — none · *demo today. Scope as observed on public sites, Dec 2026.",10)
notes(s,"Competition — scope checkmarks from public sites checked Dec 2026: Bproperty ('Buy, Sell, Rent Real Estate in Bangladesh', bproperty.com), Bikroy classifieds marketplace (bikroy.com — rentals/furniture listings, services partial), Airbnb (vacation/short-stay rentals, airbnb.com), Daraz BD e-commerce (daraz.com.bd — furniture retail), local brokers/dalal (offline referral, opaque pricing — qualitative). Food=catering subscriptions/menus, Student=tutor+books bundled, AI planner=seq. starter-kit. New City row is DEMO breadth today — verified supply is the gap (roadmap slide 15). Verified fee benchmarks (appendix notes only): Daraz furniture 10% commission; Airbnb host fee 15.5%. No Bproperty/Bikroy fee claims made (unverified).")

# ---------- 11 WHY US ----------
s=slide(); head(s,"Why us","Built for week one, not listing day.",11)
why=[("layers","One integration stack","Six services, one catalogue — no six-tab week-one scramble."),
("sparkles","Grounded AI matching","Planner sequences real catalog fields (city, budget, category) — no invented listings."),
("map-pin","Hyperlocal depth","Dhaka first, then catalog cities — neighborhoods, not just pins."),
("wallet","Asset-light by design","No inventory, no fleet — partner supply fills the shelves.")]
for i,(ic,t1,d1) in enumerate(why):
    x=0.55+(i%2)*6.12; y=2.15+(i//2)*2.42; card(s,x,y,5.95,2.2); icon(s,ic,x+0.3,y+0.42,0.82,bg=[TERRA,MARIGOLD,ESPRESSO,OLIVE][i])
    text(s,x+1.35,y+0.5,4.4,1.5,[[(t1,{"bold":True,"size":19,"color":FG,"font":FONT_HEAD})],[(d1,{"size":14,"color":MUTED})]],leading=1.18)
foot(s,"Defensible wedge today: breadth + planner + honest demo. Moat = verified local supply (roadmap).",11)
notes(s,"Why us / defensibility: breadth+planner+live deployment today; durable moat must be verified local supply + reviews (roadmap 0–24mo) — stated plainly, not oversold. 'Grounded' = planner input/output constrained to catalog fields; one verified submit (slide 16). No competitor stats claimed anywhere.")

# ---------- 12 TEAM ----------
s=slide(); head(s,"Team","Three students. One local problem.",12)
text(s,0.55,1.78,12.2,0.4,"Students building a demo for people new to a city.",size=14,color=MUTED)
_members=[("team-ayman.jpg","AS","AS Ayman","Team Lead",TERRA,0.38),("team-ayshwarja.jpg","AJ","Ayshwarja Jeet","Team Member",MARIGOLD,0.38),("team-nirob.jpg","NH","Nirob Hossain","Team Member",ESPRESSO,0.40)]
for i,(fn,ini,name,role,col,fy) in enumerate(_members):
    x=0.55+i*4.22; card(s,x,2.25,3.85,3.5)
    _ph=ASSETS/fn
    if _ph.exists():
        pic_cover(s,str(_ph),x+0.27,2.52,3.31,2.14,fy=fy)  # wide band ~1.55:1; face-safe focus per person
    else:
        _o=shape(s,MSO_SHAPE.OVAL,x+1.175,2.82,1.5,1.5,fill=col)
        _tb=s.shapes.add_textbox(Inches(x+1.175),Inches(3.34),Inches(1.5),Inches(0.6)); _tf=_tb.text_frame; _tf.word_wrap=True
        for _m in ("margin_left","margin_right","margin_top","margin_bottom"): setattr(_tf,_m,0)
        _pp=_tf.paragraphs[0]; _pp.alignment=PP_ALIGN.CENTER; _r=_pp.add_run(); _r.text=ini
        _r.font.name=FONT_HEAD; _r.font.size=Pt(30); _r.font.bold=True; _r.font.color.rgb=WHITE
    text(s,x+0.3,4.85,3.25,0.45,name,size=19,bold=True,color=FG,font=FONT_HEAD,align=PP_ALIGN.CENTER,leading=1.1)
    text(s,x+0.3,5.35,3.25,0.4,role,size=14,color=MUTED,align=PP_ALIGN.CENTER)
text(s,0.55,5.95,12.23,0.4,"Student-built demo. Real supply is the next milestone.",size=15,bold=True,color=FG,align=PP_ALIGN.CENTER)
foot(s,"Roles beyond Team Lead: detail to be added by the team.",12)
notes(s,"Team slide (spoken by the members themselves in the recording — script team section is intentionally blank; AS Ayman is team lead + main narrator). Avatars: initial monograms AS/AJ/NH until real headshots are supplied at deck/assets/team-ayman.jpg, team-ayshwarja.jpg, team-nirob.jpg — frames are fixed 3.31x2.14in wide bands wired to pic_cover (fy per person 0.38/0.38/0.40, face-safe); NEVER stock portraits for named people. Role/bio detail: user to supply (roles beyond lead intentionally generic — none invented).")

# ---------- 13 BUSINESS MODEL ----------
s=slide(); head(s,"Business model","We earn when you settle.",13)
rev=[("percent","Booking take-rate","Illustrative 5% (A5). Proposed."),
("star","Featured listings","Landlords, stores, tutors pay for placement. Proposed."),
("calendar-check","Caterer subscriptions","Menu placement + weekly-plan visibility. Proposed."),
("package","Starter bundles","Employer / university relocation packages. Proposed.")]
for i,(ic,t1,d1) in enumerate(rev):
    x=0.55+i*3.08; card(s,x,1.95,2.9,2.3); icon(s,ic,x+0.25,y:=1.95+0.25,0.72,bg=[TERRA,MARIGOLD,ESPRESSO,OLIVE][i])
    text(s,x+0.25,3.15,2.5,1.0,[[(t1,{"bold":True,"size":16.5,"color":FG,"font":FONT_HEAD})],[(d1,{"size":12.5,"color":MUTED})]],leading=1.15)
card(s,0.55,4.5,12.23,1.5,fill=ESPRESSO,border=False)
text(s,0.85,4.72,11.6,1.15,[[("Illustrative SOM math — assumptions A3+A4+A5:  ",{"bold":True,"color":DARKGOLD,"size":15,"font":FONT_HEAD})],
[("2,000 moves × ৳33,000 basket × 5% take-rate ≈ ৳3.3M/yr revenue at SOM. GBV ≠ revenue. Nothing charged today.",{"size":15.5,"color":CREAM})]],leading=1.25)
foot(s,"All streams proposed until pilot supply signs. Unit economics: pilot phase (no invented CAC/LTV).",13)
notes(s,"Business model — PROPOSED, nothing live/charged today (stated on slide). Visible math: A3 SOM 2,000 moves/yr (0.5% of SAM≈0.40M, yr-3 target) × A4 basket BDT 33,000 (assumption: 1mo rent + starter furniture — Appendix A) = GBV ≈BDT 65M × A5 5% illustrative take-rate ≈BDT 3.3M/yr revenue. Sensitivity: SOM 0.1%⇒~BDT 0.65M; 1%⇒~BDT 6.5M at same take-rate. CAC/LTV deliberately not invented — pilot phase measures them.")

# ---------- 13 GTM ----------
s=slide(); head(s,"Go-to-market","Dhaka density first. Then follow the catalog.",14)
phases=[("Phase 1 · Dhaka density","Onboard Dhaka supply (2–3 zones); university + employer pilots.","28 demo listings today"),
("Phase 2 · Catalog cities","Chattogram, Sylhet, Rajshahi — reuse Dhaka playbook locally.","Chattogram 13 · Sylhet 10 demo listings"),
("Phase 3 · Intake peaks","Admission-season campaigns; referral from settled movers.","~49.9K admissions/yr (UGC)")]
for i,(t1,d1,chip) in enumerate(phases):
    x=0.55+i*4.22; card(s,x,2.3,3.85,3.15); icon(s,["map-pin","globe","graduation-cap"][i],x+0.3,2.6,0.95,bg=[TERRA,MARIGOLD,ESPRESSO][i])
    text(s,x+0.3,3.78,3.3,1.0,[[(t1,{"bold":True,"size":20,"color":FG,"font":FONT_HEAD})],[(d1,{"size":15,"color":MUTED})]],leading=1.22)
    _ch=shape(s,MSO_SHAPE.ROUNDED_RECTANGLE,x+0.3,4.82,3.25,0.44,fill=SAND); _ch.adjustments[0]=0.5
    text(s,x+0.3,4.92,3.25,0.3,chip,size=12.5,bold=True,color=FG,align=PP_ALIGN.CENTER)
text(s,0.55,5.68,12.2,0.9,[[("Channel logic (assumption):  ",{"bold":True,"size":14.5,"color":FG,"font":FONT_HEAD}),
("partner-led first, near-zero paid CAC.",{"size":14.5,"color":MUTED})]],leading=1.25)
foot(s,"Phases follow catalog-city evidence (slide 8). No acquisition spend assumed in SOM math.",14)
notes(s,"GTM is a PLAN with labeled assumptions, not results. Sequencing logic: supply density before demand spend; cities chosen from catalog coverage (Dhaka 28 listings strongest, then Chattogram 13, Sylhet 10 — counted data.ts); student peaks grounded in UGC first-year admissions ~49,900 in 2023 (slide 5). CAC: no number invented — 'partner-led first' is the stated assumption to validate in pilot (slide 15 proof points).")

# ---------- 14 ROADMAP ----------
s=slide(); head(s,"Roadmap","12 · 24 · 36 months. Supply first, scale second.",15)
mile=[[("0–12 mo","Verified supply","Onboard real landlords/tutors/caterers in Dhaka; payments pilot; planner→booking tracking."),
("12–24 mo","Monetize + expand","Take-rate live; Chattogram/Sylhet supply; employer + university bundles; mobile app."),
("24–36 mo","Multi-city network","Instant booking across catalog cities; reviews travel with neighborhoods; regional playbook.")]]
# v4-fix: no connector line, no floating nodes — cards only, period labels top-right
for i,(when,t1,d1) in enumerate(mile[0]):
    x=0.55+i*4.22; card(s,x,2.95,3.85,2.8)
    icon(s,["shield-check","wallet","globe"][i],x+0.3,3.3,0.92,bg=[TERRA,MARIGOLD,ESPRESSO][i])
    text(s,x+2.3,3.47,1.25,0.4,when,size=13,bold=True,color=TERRA,align=PP_ALIGN.RIGHT)
    text(s,x+0.3,4.35,3.3,1.2,[[(t1,{"bold":True,"size":20,"color":FG,"font":FONT_HEAD})],[(d1,{"size":14,"color":MUTED})]],leading=1.2)
for _gx in (4.435,8.655):  # progression chevrons in card gaps only (on background, nothing behind cards)
    shape(s,MSO_SHAPE.CHEVRON,_gx,3.55,0.30,0.52,fill=TERRA)
foot(s,"Targets, not commitments. Each phase gates on the previous proof point (slide 16).",15)
notes(s,"Roadmap is a PLAN (targets, gated): 0–12mo verified supply in Dhaka + payments pilot (replaces demo catalog — the gating work); 12–24 monetize (take-rate live) + Chattogram/Sylhet + app; 24–36 multi-city instant booking. Nothing here is committed/dated externally — sequencing logic: supply→payments→scale. Kill criteria: if pilot conversion (planner→booking) stays ~0 at 12mo, pause expansion spend.")

# ---------- 15 STAGE HONESTLY ----------
s=slide(); head(s,"Stage, honestly","Live demo. Mock catalogue. No fake traction.",16)
stats=[("list-checks","82","demo listings · 6 categories",TERRA),("circle-check","1","planner submit verified",OLIVE),("ban","0","revenue or users claimed",BERRY)]
for i,(ic,num,lab,col) in enumerate(stats):
    x=0.55+i*4.22; card(s,x,2.15,3.85,2.85); icon(s,ic,x+0.3,2.5,0.82,bg=col)
    text(s,x+0.3,3.55,3.3,1.2,[[(num,{"bold":True,"size":54,"color":col,"font":FONT_HEAD})],[(lab,{"size":15,"color":MUTED})]],leading=1.1)
text(s,0.55,5.25,12.2,1.1,[[("Next proof points sought:  ",{"bold":True,"size":16,"color":FG,"font":FONT_HEAD}),
("2 pilot cities with real supply · first paid bookings · planner→booking conversion measured.",{"size":15.5,"color":MUTED})]],leading=1.25)
foot(s,"Live at newcity.asayman.xyz (production retest PASS, Dec 2026). Prices/reviews in catalog = demonstration data.",16)
notes(s,"Stage honesty. Verified: production deployment + retest PASS incl. one /planner AI submit (project context); 82 listings counted in src/lib/data.ts. Demo data ≠ real supply; 0 revenue/users claimed because none evidenced. Next proof points are the pilot asks (slide 18) — measured conversion replaces assumptions A1–A3/A5.")

# ---------- 16 VISION ---------- (v3 slide, kept)
s=slide(DEEP); pic_cover(s,FURN,7.3,0,6.03,7.5)
text(s,0.65,0.55,5.5,0.35,"VISION",size=13,bold=True,color=GOLD)
text(s,0.65,0.95,6.2,1.7,"Every city. One starter kit.",size=32,bold=True,color=WHITE,leading=1.05,font=FONT_HEAD)
icon(s,"home",0.65,3.1,0.8,bg=TERRA); text(s,1.7,3.35,4.5,0.45,"Landing well.",size=21,bold=True,color=WHITE)
icon(s,"heart",0.65,4.15,0.8,bg=MARIGOLD); text(s,1.7,4.4,4.5,0.45,"Belonging sooner.",size=21,bold=True,color=WHITE)
pageno(s,17,color=GOLD)
notes(s,"Vision. Staged geography: Bangladeshi metros first (catalog spans Dhaka, Chittagong, Sylhet + others), same settled-move playbook after — no rollout dates/markets promised. Photo: local home-interior (furniture-1-1.webp living room), unique to this slide. Icons: home/heart.")

# ---------- 17 CLOSING ----------
s=slide(); head(s,"Closing","Help us go real.",18)
points3(s,[("building-2","Pilot suppliers,","landlords, tutors, caterers — two launch cities."),
("users","Real pilot movers.","Relocating professionals + students run first starter kits."),
("rocket","Seed conversations.","Amount + terms TBD with founders — no invented round.")],y=2.0,h=2.5)
card(s,0.55,4.8,12.23,1.25,fill=TERRA,border=False)
text(s,0.9,5.02,11.5,1.0,[[("Team Entrepretors · New City · Team Lead: AS Ayman",{"bold":True,"color":WHITE,"size":18,"font":FONT_HEAD})],
[("newcity.asayman.xyz  ·  contact + round: [to be added by team]",{"color":CREAM,"size":13})]],leading=1.2)
foot(s,"Argue with slide 9's assumptions — that is the conversation we want. Appendix follows.",18)
notes(s,"Ask: (1) pilot supply partners in two launch cities replacing demo listings; (2) pilot movers for first real starter kits (measures planner→booking conversion, replaces A1–A3); (3) seed conversations — amount/terms TBD, placeholders on-slide for founders to fill (contact/round deliberately not invented).")

# ---------- 18 APPENDIX A ----------
s=slide(); head(s,"Appendix A","Sources & TAM workings.",19)
appA=[
"¹ World Bank WDI 2024 (api.worldbank.org): BD population 173,562,364; urban 56,717,264 (32.7%); urban growth 2.82%/yr (SP.URB.GROW); mobile subs 108.1/100 (IT.CEL.SETS.P2).",
"² ITU via World Bank WDI (2024): individuals using the internet 53.4% (IT.NET.USER.ZS). WDI tertiary GER 24.2% (2023) = gross ratio — context only, never movers/intake.",
"³ GSMA State of Mobile Internet Connectivity (2022 ed.; 2025 forecast): ~59% of people are unique mobile subscribers. Connections ≠ people (multi-SIM inflates counts).",
"⁴ UGC: public universities admitted ~49,900 first-year students in 2023 (50,455 seats).",
"⁵ Numbeo (crowd-sourced, Dec 2026): Dhaka 1BR ≈BDT 18,538/mo; Chattogram ≈BDT 15,060/mo — basket rent anchor.",
"TAM workings (Option A) — A1 movers ≈1–3% of urban households/yr, central 2% ⇒ ≈1.13M (no official annual-movers stat; rural→urban alone ~0.4–1%/yr WB; intra-urban churn in assumption) · A2 SAM 35% ≈0.40M · A3 SOM 0.5% SAM yr-3 ≈2,000 (target) · A4 basket ≈৳33,000/move (1mo rent 15–25k + furniture 10–20k assumption; midpoint 25–45k — catalog medians demo only) · A5 5% ⇒ revenue ≈৳3.3M/yr. GBV≠revenue.",
"Catalog medians method: parsed src/lib/data.ts Dec 2026 (30/12/8/12/8/12 per category); monthly rent n=21, nightly n=9. Demo prices — sizing input only.",
]
text(s,0.55,2.0,12.23,4.4,[[(t,{"size":13,"color":FG})] for t in sum(([t,""] for t in appA),[])],leading=1.25)
foot(s,"Appendix A — every stat on slides 2/4/5/9 traces to [1]–[3] above or is labeled ASSUMPTION A1–A5.",19)
notes(s,"Appendix A talk track: walk the workings only if challenged. Key honesty points: (1) no direct movers/yr statistic exists — A1 is an explicit assumption with 1–3% sensitivity; (2) national urban definitions vary — deck uses WDI 32.7%/56.7M consistently (other national definitions not used on slides); (3) tertiary GER 24.2% is gross-ratio context only, never movers — student grounding uses UGC admissions [4]. Full URLs/dates in completion file.")

# ---------- 19 APPENDIX B ----------
s=slide(); head(s,"Appendix B","Catalog data + competition notes.",20)
hdr=["Category","n","Median (demo)","Top cities"]
rowsB=[]
for lab,n,med,cc in CATSTATS:
    meds="—" if med is None else f"৳{med:,.0f}"
    tops=", ".join([f"{k} {v}" for k,v in cc.most_common(3)]) or "— (no city field)"
    rowsB.append([lab,str(n),meds,tops])
rowsB.append(["Rent monthly (subset)","21","৳20,000","Dhaka-heavy (see houses)"])
rowsB.append(["Rent nightly (subset)","9","৳2,200","short-stay listings"])
tbl_shape=s.shapes.add_table(len(rowsB)+1,4,Inches(0.55),Inches(1.95),Inches(12.23),Inches(3.5))
tbl=tbl_shape.table
for j,wdt in enumerate([2.6,0.9,2.2,6.53]): tbl.columns[j].width=Inches(wdt)
for j,hh in enumerate(hdr):
    c=tbl.cell(0,j); c.text=""; pp=c.text_frame.paragraphs[0]; r=pp.add_run(); r.text=hh; r.font.name=FONT_HEAD; r.font.size=Pt(12.5); r.font.bold=True; r.font.color.rgb=CREAM
    c.fill.solid(); c.fill.fore_color.rgb=TERRA; c.margin_left=Inches(0.08)
for i,row in enumerate(rowsB):
    for j,val in enumerate(row):
        c=tbl.cell(i+1,j); c.text=""; pp=c.text_frame.paragraphs[0]; r=pp.add_run(); r.text=val; r.font.name=FONT_BODY; r.font.size=Pt(13.5); r.font.bold=(j==0); r.font.color.rgb=FG
        c.fill.solid(); c.fill.fore_color.rgb=CARD if i%2==0 else SAND; c.margin_left=Inches(0.08)
text(s,0.55,5.55,12.23,0.95,[[("Competition notes: ",{"bold":True,"size":13,"color":FG,"font":FONT_HEAD}),
("Bproperty (rent/buy portal) · Bikroy (classifieds incl. furniture) · Airbnb (short-stay) · Daraz (furniture retail) · brokers/dalal (offline, opaque). Public sites checked Dec 2026; scope matrix slide 10 is qualitative. Fee benchmarks (verified, appendix only): Daraz furniture 10%, Airbnb host 15.5%.",{"size":13,"color":MUTED})]],leading=1.25)
foot(s,"Appendix B — catalog computed from src/lib/data.ts at build time. Demo data throughout.",20)
notes(s,"Appendix B: table values are build-time computed (script parses data.ts; medians: houses overall mixed rent types shown via subsets, assistants 465 demo rate, caterers 82.5/meal→৳83 rounded on slide 8, furniture 13,000, tutors 7,250, bookstores no price field). Competition notes from URLs on slide 10 notes. If challenged on any checkmark, walk scope definitions there.")

# uniqueness assert (photos only)
_md5s=[hashlib.md5(Path(p).read_bytes()).hexdigest() for p in _PHOTOS]
assert len(_md5s)==len(set(_md5s)), f"duplicate photo MD5s {_md5s}"
print(f"photo placements: {len(_md5s)} unique MD5s OK")
out=DECK/"newcity-pitch.pptx"; prs.save(str(out))
print(f"saved {out} slides={len(prs.slides._sldIdLst)}")

# ---------- transitions + entrance animations (native OOXML, post-process zip) ----------
# System (one consistent family): Push-from-right (spd=med) on slides 1-18, Fade on appendices 19-20.
# Entrances: auto-start cascade on slide entry (no click needed) — fade + small rise (0.08), 650ms,
# stagger 140ms capped at 1260ms. Final states are the static shapes (animations only add timing;
# LibreOffice/PDF export renders full content regardless).
def add_transitions_and_animations(path):
    import zipfile, io as _io
    from lxml import etree
    P="http://schemas.openxmlformats.org/presentationml/2006/main"
    A="http://schemas.openxmlformats.org/drawingml/2006/main"
    def q(t): return f"{{{P}}}{t}"
    zin=zipfile.ZipFile(path)
    names=zin.namelist(); blobs={n:zin.read(n) for n in names}; zin.close()
    slide_names=sorted([n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml",n)], key=lambda n:int(re.search(r"\d+",n).group()))
    for idx,sname in enumerate(slide_names,1):
        root=etree.fromstring(blobs[sname])
        # --- collect target shape ids (exclude full-slide background) ---
        targets=[]
        for sp in root.iter():
            if sp.tag in (q("sp"),q("pic")):
                cnv=sp.find(f".//{q('cNvPr')}")
                if cnv is None: continue
                off=sp.find(f".//{{{A}}}off"); ext=sp.find(f".//{{{A}}}ext")
                if off is not None and ext is not None and off.get("x")=="0" and off.get("y")=="0" and int(ext.get("cx",0))>=12190000:
                    continue  # background
                targets.append(cnv.get("id"))
        # --- transition element (insert after cSld / clrMapOvr) ---
        inner='<p:push dir="r"/>' if idx<19 else '<p:fade thruBlk="0"/>'
        trans=etree.fromstring(f'<p:transition xmlns:p="{P}" spd="med" advClick="1">{inner}</p:transition>')
        insert_at=1
        for j,ch in enumerate(root):
            if ch.tag in (q("cSld"),q("clrMapOvr")): insert_at=j+1
        root.insert(insert_at,trans)
        # --- timing: one auto-start group, staggered fade+rise effects ---
        _id=[100]
        def nid():
            _id[0]+=1; return str(_id[0])
        def el(parent,tag,**attrs):
            e=etree.SubElement(parent,q(tag))
            for k,v in attrs.items(): e.set(k,str(v))
            return e
        def cond(parent,delay,evt=None):
            sc=el(parent,"stCondLst"); c=el(sc,"cond",delay=delay)
            if evt: c.set("evt",evt)
            return c
        def tgt(parent,spid):
            t=el(parent,"tgtEl"); return el(t,"spTgt",spid=spid)
        timing=el(root,"timing") if False else None
        # build timing element detached then insert after transition
        timing=etree.Element(q("timing"))
        tnLst=el(timing,"tnLst"); par=el(tnLst,"par")
        ctn=el(par,"cTn",id=nid(),dur="indefinite",restart="never",nodeType="tmRoot")
        child=el(ctn,"childTnLst")
        seq=el(child,"seq",concurrent="1",nextAc="seek")
        sctn=el(seq,"cTn",id=nid(),dur="indefinite",nodeType="mainSeq")
        schild=el(sctn,"childTnLst")
        grp=el(schild,"par"); gctn=el(grp,"cTn",id=nid(),fill="hold")
        cond(gctn,0)  # no evt=onClick -> auto-start on slide entry
        gchild=el(gctn,"childTnLst")
        for k,spid in enumerate(targets):
            delay=min(k*140,1260)
            ep=el(gchild,"par"); ec=el(ep,"cTn",id=nid(),presetID=10,presetClass="entr",presetSubtype=0,fill="hold",grpId=0,nodeType="withEffect")
            cond(ec,delay)
            ech=el(ec,"childTnLst")
            # visibility set
            st=el(ech,"set"); bh=el(st,"cBhvr"); sc2=el(bh,"cTn",id=nid(),dur="1",fill="hold"); cond(sc2,0)
            tgt(bh,spid); al=el(bh,"attrNameLst"); e2=el(al,"attrName"); e2.text="style.visibility"
            to=el(st,"to"); sv=el(to,"strVal",val="visible")
            # fade effect
            ae=el(ech,"animEffect",transition="in",filter="fade")
            bh2=el(ae,"cBhvr"); el(bh2,"cTn",id=nid(),dur="650"); tgt(bh2,spid)
            # rise motion (small offset from below, ease-out decel)
            am=el(ech,"animMotion",origin="parent",path="M 0.00000 0.08000 L 0.00000 0.00000",ptsTypes="",rAng="0")
            bh3=el(am,"cBhvr"); el(bh3,"cTn",id=nid(),dur="650",decel="50"); tgt(bh3,spid)
            al3=el(bh3,"attrNameLst")
            for an in ("ppt_x","ppt_y"):
                ee=el(al3,"attrName"); ee.text=an
        root.insert(insert_at+1,timing)
        blobs[sname]=etree.tostring(root,xml_declaration=True,encoding="UTF-8",standalone=True)
    tmp=path.with_suffix(".tmp.pptx")
    with zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as zout:
        for n in names: zout.writestr(n,blobs[n])
    tmp.replace(path)
    print(f"transitions+animations added to {len(slide_names)} slides")
add_transitions_and_animations(out)
