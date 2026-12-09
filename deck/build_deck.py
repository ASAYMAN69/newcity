#!/usr/bin/env python3
"""New City pitch deck v2 — icons, <40 words/slide, direct voice. python-pptx, 16:9.
Icons: Lucide (ISC, lucide-static via jsDelivr), recolored to brand, rasterized
(cairosvg -> PNG, magick resize; fallback DejaVu glyph in brand circle)."""
import subprocess, sys, urllib.request
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
DECK = Path(__file__).resolve().parent
ASSETS, ICONS, RAW = DECK/"assets", DECK/"icons", DECK/"icons"/"raw"
for d in (ASSETS, ICONS, RAW): d.mkdir(parents=True, exist_ok=True)

# v3 site scheme (src/app/globals.css + DESIGN.md, exact HSL->hex)
PAPER=RGBColor(0xF9,0xF5,0xEE); FG=RGBColor(0x39,0x28,0x1D); CARD=RGBColor(0xFD,0xFB,0xF7)
CREAM=RGBColor(0xFC,0xF9,0xF3); SAND=RGBColor(0xEA,0xDD,0xCC); MUTEDFG=RGBColor(0x76,0x58,0x42)
TERRA=RGBColor(0xAB,0x3F,0x21); MARIGOLD=RGBColor(0xF0,0x9A,0x0F); ESPRESSO=RGBColor(0x22,0x1A,0x16)
DARKFG=RGBColor(0xF0,0xE8,0xDB); LTTERRA=RGBColor(0xE4,0x7B,0x58); DARKGOLD=RGBColor(0xF2,0xAA,0x36)
BORDERC=RGBColor(0xDB,0xCB,0xB8); OLIVE=RGBColor(0x64,0x8D,0x49); CINNAMON=RGBColor(0xCB,0x80,0x4D); BERRY=RGBColor(0xB1,0x43,0x56)
# v2 aliases remapped to v3 tokens
DEEP=ESPRESSO; TEAL=TERRA; BLUE=MARIGOLD; ORANGE=CINNAMON; PURPLE=BERRY
PALE=PAPER; MIST=SAND; WHITE=CREAM; GOLD=DARKGOLD; INK=FG; MUTED=MUTEDFG
FONT_HEAD="Bricolage Grotesque"; FONT_BODY="Hind Siliguri"; FONT=FONT_BODY
W,H=Inches(13.333),Inches(7.5)

def img(name, rel):
    src=ROOT/"public/images"/rel; out=ASSETS/(name+".jpg")
    if not out.exists():
        im=Image.open(src).convert("RGB"); im.thumbnail((1600,1600)); im.save(out,quality=88)
    return str(out)
# Unique photo per placement (v3-fix). Provenance: public/images/<rel>
HERO=img("hero","hero.webp")                                   # S1 Dhaka street (unique)
FURN=img("furn","furniture/furniture-1-1.webp")                # S10 home interior (unique)
PH_HOME2=img("house2","houses/house-2-1.webp")                 # S2 home
PH_FOOD2=img("caterer2","food/caterer-2-1.webp")               # S2 food
PH_HELP2=img("assistant4","people/assistant-4.webp")           # S2 help (clean bg, face in band)
PH_S3A=img("house14","houses/house-14-1.webp")                 # S3 arrive
PH_S3B=img("furn6","furniture/furniture-6-1.webp")             # S3 settle (cozy living room)
PH_S3C=img("tutor11","people/tutor-11.webp")                   # S3 belong (smiling civilian)
PH_S4A=img("house2int","houses/house-2-2.webp")                # S4 planner (warm home interior)
PH_S4B=img("house11","houses/house-11-1.webp")                 # S4 listings (Dhaka)
PH_S4C=img("house9","houses/house-9-1.webp")                   # S4 Sylhet townhouse (Amberkhana listing)

# ---------- icons ----------
_try_cairo=None
def _cairosvg():
    global _try_cairo
    if _try_cairo is None:
        try:
            import cairosvg as c; _try_cairo=c
        except Exception: _try_cairo=False
    return _try_cairo

def icon_png(name, hexcolor):
    """Lucide SVG -> brand-recolored 256px PNG. Returns path or None."""
    tag=hexcolor.lstrip("#").lower()
    out=ICONS/f"{name}-{tag}.png"
    if out.exists(): return str(out)
    svg=RAW/f"{name}.svg"
    if not svg.exists():
        try:
            urllib.request.urlretrieve(f"https://cdn.jsdelivr.net/npm/lucide-static/icons/{name}.svg", svg)
        except Exception as e:
            print(f"icon fetch failed {name}: {e}", file=sys.stderr); return None
    tmp=ICONS/f".tmp-{name}-{tag}.svg"
    tmp.write_text(svg.read_text().replace("currentColor", "#"+tag))
    raw=ICONS/f".tmp-{name}-{tag}-512.png"
    ok=False
    cairo=_cairosvg()
    if cairo:
        try:
            cairo.svg2png(url=str(tmp), write_to=str(raw), output_width=512, output_height=512); ok=True
        except Exception as e: print(f"cairosvg failed {name}: {e}", file=sys.stderr)
    if not ok:
        r=subprocess.run(["magick","-background","none","-density","288",str(tmp),"-resize","512x512",str(raw)],capture_output=True)
        ok = r.returncode==0 and raw.exists()
    if not ok: return None
    subprocess.run(["magick",str(raw),"-resize","256x256",str(out)],capture_output=True)
    if not out.exists(): return None
    # legibility check: some opaque stroke pixels, not blank/full
    try:
        a=Image.open(out).convert("RGBA").split()[3]
        import numpy as np; frac=float((np.array(a)>10).mean())
        if not (0.01<frac<0.70): print(f"icon {name} low coverage {frac:.3f}",file=sys.stderr); return None
    except Exception: pass
    tmp.unlink(missing_ok=True); raw.unlink(missing_ok=True)
    return str(out)

GLYPH={"home":"⌂","utensils":"●","users":"●","luggage":"●","key-round":"★","heart":"★","sparkles":"★",
       "layout-grid":"●","map-pin":"●","search":"●","scale":"●","calendar-check":"●","truck":"➜","target":"●",
       "layers":"●","shield-check":"★","percent":"%","star":"★","package":"●","circle-check":"✓","ban":"●",
       "rocket":"➜","handshake":"●","building-2":"●","globe":"●","list-checks":"●"}

prs=Presentation(); prs.slide_width,prs.slide_height=W,H; BLANK=prs.slide_layouts[6]
def slide(bg=PALE):
    s=prs.slides.add_slide(BLANK)
    r=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,W,H); r.fill.solid(); r.fill.fore_color.rgb=bg
    r.line.fill.background(); r.shadow.inherit=False; return s
def shape(s,kind,x,y,w,h,fill=None):
    sh=s.shapes.add_shape(kind,Inches(x),Inches(y),Inches(w),Inches(h)); sh.shadow.inherit=False
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb=fill
    sh.line.fill.background(); return sh
def card(s,x,y,w,h,fill=CARD):
    c=shape(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h,fill); c.adjustments[0]=0.07
    c.line.color.rgb=BORDERC; c.line.width=Pt(1); return c
def text(s,x,y,w,h,runs,size=16,bold=False,color=INK,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,leading=1.08,font=None):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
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
_PHOTOS_USED=[]
def pic_cover(s,path,x,y,w,h,fx=0.5,fy=0.5):
    """Add picture filling frame (x,y,w,h inches) with cover-crop: crop
    fractions computed from source vs frame aspect so displayed aspect == frame
    aspect (zero stretching). fx/fy = focus point (0=top/left, 1=bottom/right,
    default center — use fy~0.3 for portraits). Asserts <=2% deviation;
    registers photo for deck-wide MD5-uniqueness check."""
    im=Image.open(path); sw,sh=im.size; sa=sw/sh; fa=w/h
    p=s.shapes.add_picture(path,Inches(x),Inches(y),Inches(w),Inches(h))
    if sa>fa:
        c=1-fa/sa; p.crop_left=c*fx; p.crop_right=c*(1-fx)
    elif sa<fa:
        c=1-sa/fa; p.crop_top=c*fy; p.crop_bottom=c*(1-fy)
    disp=((1-p.crop_left-p.crop_right)*sw)/((1-p.crop_top-p.crop_bottom)*sh)
    assert abs(disp/fa-1)<0.02, f"cover aspect mismatch {path}: disp {disp:.3f} vs frame {fa:.3f}"
    _PHOTOS_USED.append(path)
    return p
def pageno(s,n,color=TEAL): text(s,12.6,7.05,0.5,0.35,str(n),size=11,bold=True,color=color,align=PP_ALIGN.RIGHT)
def icon(s,name,x,y,size=0.62,bg=TEAL,hexcolor="FFFFFF"):
    """Brand circle + white Lucide icon (fallback: DejaVu glyph text)."""
    shape(s,MSO_SHAPE.OVAL,x,y,size,size,fill=bg)
    p=icon_png(name,hexcolor)
    pad=size*0.24
    if p: pic(s,p,x+pad,y+pad,size-2*pad,size-2*pad)
    else:
        tb=s.shapes.add_textbox(Inches(x),Inches(y+size*0.18),Inches(size),Inches(size*0.65)); tf=tb.text_frame; tf.word_wrap=True
        for m in ("margin_left","margin_right","margin_top","margin_bottom"): setattr(tf,m,0)
        pp=tf.paragraphs[0]; pp.alignment=PP_ALIGN.CENTER; r=pp.add_run(); r.text=GLYPH.get(name,"●")
        r.font.name="DejaVu Sans"; r.font.size=Pt(20); r.font.bold=True; r.font.color.rgb=WHITE
def head(s,kicker,headline,n,kcolor=TEAL):
    text(s,0.55,0.45,10,0.35,kicker.upper(),size=13,bold=True,color=kcolor)
    text(s,0.55,0.85,12.2,1.0,headline,size=30,bold=True,color=FG,leading=0.98,font=FONT_HEAD)
    pageno(s,n)
def point_cards(s,points,y=2.15,h=2.5):
    """points: list of (icon, bold-part, rest, circle-color). ≤6 words each incl bold."""
    cols=[TERRA,MARIGOLD,ESPRESSO]
    for i,(ic,b,rest) in enumerate([(p[0],p[1],p[2]) for p in points]):
        x=0.55+i*4.22; card(s,x,y,3.85,h)
        icon(s,ic,x+0.3,y+0.3,0.85,bg=cols[i%3])
        text(s,x+0.3,y+1.35,3.3,h-1.5,[[(b,{"bold":True,"size":20,"color":FG,"font":FONT_HEAD})],[(rest,{"size":17,"color":MUTED})]],leading=1.15) if rest else \
        text(s,x+0.3,y+1.35,3.3,h-1.5,[[(b,{"bold":True,"size":20,"color":FG,"font":FONT_HEAD})]],leading=1.15)

# ---------- 1 TITLE (≤30 words) ----------
s=slide(DEEP); pic_cover(s,HERO,6.4,0,6.93,7.5)
text(s,0.65,0.55,5.2,0.4,"NEW CITY",size=15,bold=True,color=GOLD)
text(s,0.65,1.45,5.5,2.0,"Your guide to settling in a new city.",size=38,bold=True,color=WHITE,leading=1.04,font=FONT_HEAD)
text(s,0.65,3.7,5.2,0.5,"Rentals, help, food, furniture, books, tutors.",size=16,color=MIST)
for i,ic in enumerate(["home","utensils","users","heart"]):
    icon(s,ic,0.65+i*0.95,4.45,0.72,bg=TEAL)
card(s,0.65,5.55,5.1,0.9,fill=TEAL)
text(s,0.9,5.78,4.7,0.5,[[("LIVE DEMO  ",{"bold":True,"color":WHITE,"size":14}),("newcity.asayman.xyz",{"color":WHITE,"size":14})]])
text(s,0.65,6.75,5.2,0.4,"Investor pitch — Dec 2026",size=11,color=MIST)
notes(s,"Title. One-liner verbatim from site (src/app/layout.tsx). Six categories = six live services. Icon row: home=rental, utensils=catering, users=people, heart=settling in. State upfront: live demo, demo catalog — honesty slide is #9. Photo: public/images/hero.webp (Dhaka city street).")

# ---------- 2 PROBLEM ----------
s=slide(); head(s,"Problem","Renting in a new city takes six separate hunts.",2)
point_cards(s,[("home","Find a home.","Alone."),("utensils","Eat. Furnish.","Cope."),("users","Hire help.","By chance.")],y=2.1,h=2.3)
pic_cover(s,PH_HOME2,0.55,4.75,4.0,2.0); pic_cover(s,PH_FOOD2,4.72,4.75,4.0,2.0); pic_cover(s,PH_HELP2,8.89,4.75,3.89,2.0,fy=0.44)
notes(s,"Problem, cut to 3 points (v1 had 6 cards). The six hunts mirror the six live categories in src/lib/data.ts. No sourced '% struggle' statistic exists — none claimed. Photos are demo listings. Detail: agents/word-of-mouth for homes, chance referrals for assistants, no menus/prices for caterers, shop-by-shop furniture, invisible bookstore catalogs, late tutor discovery.")

# ---------- 3 RELATE ----------
s=slide(); head(s,"Relate","Week one decides if a city feels like home.",3)
point_cards(s,[("luggage","Day 1:","you land."),("key-round","Week 1:","you settle."),("heart","Week 4:","you belong.")],y=2.1,h=2.3)
pic_cover(s,PH_S3A,0.55,4.75,4.0,2.0); pic_cover(s,PH_S3B,4.72,4.75,4.0,2.0); pic_cover(s,PH_S3C,8.89,4.75,3.89,2.0,fy=0.44)
notes(s,"Relate timeline. Nightly stays exist in catalog (7 of 30 houses nightly, 21 monthly — counted src/lib/data.ts) — the Day-1 landing pad. For students arriving for admission season, professionals relocating, families following a job: same sequence, different stakes.")

# ---------- 4 SOLUTION ----------
s=slide(); head(s,"Solution","One app. Week one, handled.",4)
point_cards(s,[("sparkles","Planner builds","your month."),("layout-grid","82 listings.","Six services."),("map-pin","Dhaka to Sylhet,","covered.")],y=2.1,h=2.3)
pic_cover(s,PH_S4A,0.55,4.75,4.0,2.0); pic_cover(s,PH_S4B,4.72,4.75,4.0,2.0); pic_cover(s,PH_S4C,8.89,4.75,3.89,2.0)
notes(s,"Solution. AI planner at /planner — one submit verified end-to-end in production retest (project context). 82 = 30 houses+12 assistants+8 caterers+12 furniture+8 bookstores+12 tutors, counted in src/lib/data.ts. Cities in catalog include Dhaka, Chittagong, Sylhet, Khulna, Rajshahi, Rangpur, Barisal, Bogura. Catalog is DEMO data — real supply is the pilot ask (slide 11).")

# ---------- 5 HOW IT WORKS ----------
s=slide(); head(s,"How it works","Three steps. No calling around.",5)
point_cards(s,[("search","Discover:","browse all six."),("scale","Compare:","prices, ratings, photos."),("calendar-check","Settle:","planner sequences everything.")],y=2.15,h=3.4)
notes(s,"How it works. Compare detail = actual data fields: rent type, bedrooms, specialties, weekly menus, materials/dimensions, ratings (src/lib/data.ts interfaces). Planner sequences the first month; user then revisits neighborhoods as routines form.")

# ---------- 6 MARKET (giant numerals) ----------
s=slide(DEEP)
text(s,0.55,0.45,10,0.35,"MARKET",size=13,bold=True,color=GOLD)
text(s,0.55,0.82,12.2,0.8,"Big cities. Constant moves.",size=30,bold=True,color=WHITE,font=FONT_HEAD)
rows=[("users","TAM","56.7M","urban residents",TERRA,7.4),
      ("truck","EACH YEAR","≈1.7M","move or resettle",CINNAMON,6.2),
      ("map-pin","SAM","≈0.60M","movers reachable",BERRY,5.2),
      ("target","SOM","≈3,000","moves, year-3 target",OLIVE,4.4)]
for i,(ic,lab,num,sub,col,wdt) in enumerate(rows):
    y=1.95+i*1.18
    shape(s,MSO_SHAPE.ROUNDED_RECTANGLE,0.55,y,wdt,1.02,fill=col)
    icon(s,ic,0.8,y+0.19,0.64,bg=WHITE,hexcolor="221A16")
    text(s,1.65,y+0.12,wdt-1.2,0.85,
         [[(lab+"  ",{"bold":True,"color":WHITE,"size":12}),(num,{"bold":True,"color":WHITE,"size":30,"font":FONT_HEAD})],
          [(sub,{"color":WHITE,"size":13})]],leading=1.0)
text(s,0.55,6.78,10,0.3,"Assumptions + sources: speaker notes.",size=10,color=MIST)
pageno(s,6,color=GOLD)
notes(s,"MARKET — full sourcing (demoted from slide by design, still assumption-labeled): SOURCED (World Bank WDI 2024, api.worldbank.org, fetched Dec 2026): population 173,562,364; urban 56,717,264 (32.7%); mobile subscriptions 108.08/100 (2024, context). CATALOG-DERIVED (src/lib/data.ts): median monthly rent BDT 20,000 (n=21), median furniture BDT 13,000 (n=12). ASSUMPTIONS: A1 3%/yr of urban residents move/resettle (range 2–5% ⇒ TAM GBV BDT 37B–94B) →≈1.70M movers/yr. A2 SAM=35% of movers (covered metros+online) →≈0.60M. A3 SOM=0.5% of SAM by year 3 (TARGET, not traction) →≈3,000 moves. A4 basket GBV BDT 33,000/mover (rent+furniture medians) → TAM GBV≈BDT56B, SAM≈BDT20B, SOM≈BDT0.10B. A5 illustrative 5% take-rate → SOM revenue≈BDT5M/yr; GBV≠revenue; no USD conversion. Replace A1–A3 with pilot data before quoting externally. Icons: users/truck/map-pin/target.")

# ---------- 7 WHY US ----------
s=slide(); head(s,"Why us","Built for week one, not listing day.",7)
point_cards(s,[("layers","Six services.","One catalogue."),("sparkles","AI planner,","live today."),("shield-check","Demo data,","clearly labelled.")],y=2.15,h=3.2)
notes(s,"Why us. Alternatives today (agents, classifieds, social groups) are qualitative — no competitor stats claimed (none sourced). Live product = deployed Next.js app, production retest PASS incl. /planner submit. Founder bios: none in project context — add before external use.")

# ---------- 8 BUSINESS MODEL ----------
s=slide(); head(s,"Business model","We earn when you settle.",8)
point_cards(s,[("percent","Booking take-rate.","Proposed."),("star","Featured placements.","Proposed."),("package","Starter bundles.","Proposed.")],y=2.15,h=3.2)
notes(s,"Business model is PROPOSED, not operating — nothing is charged today. 5% take-rate is illustrative assumption A5 only (sizes slide 6 SOM revenue); featured placement and starter bundles (relocating professionals/institutions) are pilot-phase proposals. Pricing to be set with pilot supply partners.")

# ---------- 9 STAGE HONESTLY ----------
s=slide(); head(s,"Stage, honestly","Live demo. Mock catalogue. No fake traction.",9)
stats=[("list-checks","82","demo listings",TERRA),("circle-check","1","verified planner submit",OLIVE),("ban","0","revenue claimed",BERRY)]
for i,(ic,num,lab,col) in enumerate(stats):
    x=0.55+i*4.22; card(s,x,2.15,3.85,3.3)
    icon(s,ic,x+0.3,2.45,0.85,bg=col)
    text(s,x+0.3,3.5,3.3,1.7,[[(num,{"bold":True,"size":60,"color":col,"font":FONT_HEAD})],[(lab,{"size":18,"color":MUTED})]],leading=1.05)
notes(s,"Stage honesty. Verified: production deployment at newcity.asayman.xyz, retest PASS incl. one successful /planner AI submit (project context); 82 listings counted in src/lib/data.ts (30/12/8/12/8/12 across 6 categories). Listings/people/prices/reviews are demonstration data, not real supply — the 0 is deliberate: no users/revenue claimed because none evidenced. Real supplier onboarding is the gating work.")

# ---------- 10 VISION ----------
s=slide(DEEP)
pic_cover(s,FURN,7.3,0,6.03,7.5)  # Bangladesh home interior (sofa/living-room photo from local catalog), replaces v1 pavilion
text(s,0.65,0.55,5.5,0.35,"VISION",size=13,bold=True,color=GOLD)
text(s,0.65,0.95,6.2,1.7,"Every city. One starter kit.",size=32,bold=True,color=WHITE,leading=1.05,font=FONT_HEAD)
icon(s,"home",0.65,3.1,0.8,bg=TEAL)
text(s,1.7,3.35,4.5,0.45,"Landing well.",size=21,bold=True,color=WHITE)
icon(s,"heart",0.65,4.15,0.8,bg=BLUE)
text(s,1.7,4.4,4.5,0.45,"Belonging sooner.",size=21,bold=True,color=WHITE)
pageno(s,10,color=GOLD)
notes(s,"Vision. Staged geography: Bangladeshi metros first (catalog spans Dhaka, Chittagong, Sylhet + others), same settled-move playbook after — no rollout dates/markets promised. Photo replaced per v2 brief: local home-interior photo (furniture-1-1.webp living room) instead of v1's generic pavilion/garden exterior. Icons: home/heart.")

# ---------- 11 CLOSING ----------
s=slide(); head(s,"Closing","Help us go real.",11)
point_cards(s,[("building-2","Pilot suppliers,","two cities."),("users","Real pilot","movers."),("rocket","Seed talks.","Terms TBD.")],y=2.1,h=2.5)
card(s,0.55,4.95,12.23,1.3,fill=TEAL)
text(s,0.9,5.35,11.5,0.6,[[("Try it live:  ",{"bold":True,"color":WHITE,"size":20}),("newcity.asayman.xyz",{"color":WHITE,"size":20})]])
notes(s,"Ask: (1) pilot supply partners (landlords, tutors, caterers, furniture stores) in two launch cities to replace demo listings with real ones; (2) pilot movers (students/relocating professionals) for first real starter kits; (3) seed conversations — amount/terms TBD by founders, deliberately no invented round or valuation. Add founder contact before external sending (none in project context). Icons: building-2/users/rocket.")

# Deck-wide photo uniqueness (icons excluded): no MD5 may repeat across placements
import hashlib
_md5s=[hashlib.md5(Path(p).read_bytes()).hexdigest() for p in _PHOTOS_USED]
assert len(_md5s)==len(set(_md5s)), f"duplicate photo MD5s: {_md5s}"
print(f"photo placements: {len(_md5s)} unique MD5s OK")
out=DECK/"newcity-pitch.pptx"; prs.save(str(out))
print(f"saved {out} slides={len(prs.slides._sldIdLst)}")
