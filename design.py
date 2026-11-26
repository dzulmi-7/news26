#!/usr/bin/env python3
"""Design-time generator for the 26 November 2026 newspaper front page.

Runs with PIL at design time only; the shipped runtime is main.py, which
copies the committed entry.png to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (242, 238, 228)
INK = (24, 23, 26)
FAINT = (120, 114, 104)
RULE = (168, 160, 148)
RED = (146, 26, 26)
BOX = (233, 228, 216)
BODY = (58, 56, 60)

FD = "/usr/share/fonts/truetype/dejavu/"
def serif(sz): return ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", sz)
def serif_r(sz): return ImageFont.truetype(FD + "DejaVuSerif.ttf", sz)
def sans(sz): return ImageFont.truetype(FD + "DejaVuSans.ttf", sz)
def sansb(sz): return ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", sz)
def monob(sz): return ImageFont.truetype(FD + "DejaVuSansMono-Bold.ttf", sz)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 34
CW = W - 2 * M

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, lh):
    for ln in wrap(text, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 6], fill=INK)
f = sansb(13)
d.text((M, 15), "WORLD EDITION · 32 STORIES, ONE DAY", font=f, fill=RED)
t2 = "ALL TIMES UTC · SEVEN REGIONS"
d.text((W - M - d.textlength(t2, font=f), 15), t2, font=f, fill=FAINT)
d.line([M, 34, W - M, 34], fill=INK, width=2)

# Thanksgiving seal, right of masthead
seal_t = "THANKSGIVING"
seal_b = "DAY · U.S."
f_seal = sansb(13)
sw = max(d.textlength(seal_t, font=f_seal), d.textlength(seal_b, font=f_seal)) + 20
sx = W - M - sw
sy0 = 66
d.rectangle([sx, sy0, sx + sw, sy0 + 40], fill=RED)
d.text((sx + (sw - d.textlength(seal_t, font=f_seal)) / 2, sy0 + 4), seal_t, font=f_seal, fill=PAPER)
d.text((sx + (sw - d.textlength(seal_b, font=f_seal)) / 2, sy0 + 22), seal_b, font=f_seal, fill=PAPER)

f_day = sansb(13)
wt = "THURSDAY"
d.text(((W - d.textlength(wt, font=f_day)) / 2, 40), wt, font=f_day, fill=INK)

avail = sx - 44 - M
f_mast = serif(72)
mt = "26 NOVEMBER 2026"
while d.textlength(mt, font=f_mast) > avail:
    f_mast = serif(f_mast.size - 1)
mw = d.textlength(mt, font=f_mast)
d.text((M + (avail - mw) / 2, 62), mt, font=f_mast, fill=INK)
d.line([M, 154, W - M, 154], fill=INK, width=2)

# ---------------- lead story ----------------
y = 162
d.text((M, y), "LEAD · NEW YORK · STORM", font=sansb(13), fill=RED)

f_lead = serif(36)
lead = "Macy's 100th parade postponed to Saturday"
while d.textlength(lead, font=f_lead) > CW:
    f_lead = serif(f_lead.size - 1)
d.text((M, y + 20), lead, font=f_lead, fill=INK)

lead_body = ("A nor'easter with 60 mph gusts pushed the centennial parade off Thanksgiving Day for the "
             "first time in 100 years.")
yy = block(M, y + 66, lead_body, sans(14), CW, INK, 19)

# storm facts strip
rsy = yy + 8
d.rectangle([M, rsy, W - M, rsy + 24], fill=BOX, outline=RULE, width=1)
f_rs = sansb(12)
rs = "PARADE №100  ·  GUSTS 60 MPH  ·  NEW DATE SAT NOV 28, 8:30 A.M.  ·  FIRST DELAY IN A CENTURY"
d.text(((W - d.textlength(rs, font=f_rs)) / 2, rsy + 6), rs, font=f_rs, fill=INK)
d.line([M, rsy + 36, W - M, rsy + 36], fill=INK, width=2)

# ---------------- also leading ----------------
ay = rsy + 46
d.text((M, ay), "ALSO LEADING", font=sansb(13), fill=RED)
alsos = [
    ("MUMBAI", "India marks 18 years since 26/11",
     "166 dead in 2008; Constitution Day, 77."),
    ("GENEVA", "Gukesh, Sindarov play Game 3 today",
     "Title match level 1-1; Sindarov takes white."),
    ("WASHINGTON", "US proposes tariffs on 14 partners",
     "China 20%; nothing in force yet."),
]
al_w = (CW - 2 * 16) / 3
f_ah = serif_r(15)
f_ab = sans(12)
ax = M
for tag, head, body in alsos:
    d.text((ax, ay + 19), tag, font=sansb(11), fill=RED)
    block(ax, ay + 34, head, f_ah, al_w - 12, INK, 18)
    block(ax, ay + 53, body, f_ab, al_w - 12, BODY, 14)
    if ax > M:
        d.line([ax - 8, ay + 19, ax - 8, ay + 66], fill=RULE, width=1)
    ax += al_w + 16
d.line([M, ay + 72, W - M, ay + 72], fill=INK, width=2)
GRID_TOP = ay + 80

# ---------------- region grid ----------------
GAP = 12
CWID = (CW - 2 * GAP) // 3
INNER = CWID - 18
f_rh = sansb(15)
f_sh = serif_r(16)
f_sb = sans(12)
LH_H, LH_B = 18, 14
HDR = 22
CNT = sansb(10)

groups = [
    ("AMERICAS", [
        ("Colombia frees 20 hostages", "Cartagena siege over; 1 gunman dead, 4 held."),
        ("Nvidia sell-off sinks Wall St", "Nvidia −4%, Nasdaq −0.6%, VIX near 28."),
        ("Army blows up 5 t of explosives", "Iowa depot: unstable lead stockpile destroyed."),
        ("Jobless claims fall to 187,000", "Big weekly drop, far below forecasts."),
    ]),
    ("EUROPE", [
        ("Russian strikes cut 5 regions", "Zaporizhzhia NPP: 17th outage; 5 dead."),
        ("Ukraine downs drone with laser", "Blysk laser's world-first kill of a Geran."),
        ("Russian war dead near 500,000", "Hacked records: 490,334 soldiers, BBC says."),
        ("EU quotas on Chinese cars", "Brussels warns of \"serious injury\" to industry."),
    ]),
    ("MIDDLE EAST", [
        ("Houthis claim Ras Tanura hit", "Fires at refinery; Saudis downed 4 drones."),
        ("Two tankers hit mines at Hormuz", "IRGC: ships burned on unauthorised route."),
        ("Hamas security chief killed", "Al-Shati camp: chief, wife, 2 daughters killed."),
        ("Gaza UN sackings unfounded", "Tribunal: unproven Israeli allegations."),
    ]),
    ("ASIA", [
        ("Bangladesh garment wage +36%", "Tk17,000 from December, up from Tk12,500."),
        ("First Pakistani in orbit", "Shenzhou-24 docks in 3.5 hrs; Zeeshan Ali, 40."),
        ("Xi probes hit Shanghai chief", "Politburo's Chen Jining; no details given."),
        ("Malaysia sues Google for RM600m", "74,703 YouTube reports went unanswered."),
    ]),
    ("AFRICA", [
        ("Cairo tanker fire kills 31", "Ring Road blaze chars two dozen cars; 21 hurt."),
        ("Sudan drone strikes kill 19", "RSF hits Blue Nile; six women among dead."),
        ("Elephant kills Swiss tourist", "Herd charges six hikers on Mount Cameroon."),
        ("Coalition strikes Hodeidah", "Jets hit the port after Houthi attacks."),
    ]),
    ("OCEANIA · WORLD", [
        ("Solomon Is. signs Australia pact",
         "A$740m over 10 years; treaty bans foreign bases on its soil."),
        ("Saudi national jailed 45 years",
         "Sentence handed down by an Iraqi court, wire reports say."),
        ("Hera reveals DART crater",
         "Images show the impact scar is nearly as wide as the asteroid."),
    ]),
]

def card_need(stories):
    h = HDR + 6
    for i, (head, body) in enumerate(stories):
        h += len(wrap(head, f_sh, INNER)) * LH_H
        h += len(wrap(body, f_sb, INNER)) * LH_B
        if i < len(stories) - 1:
            h += 8
    return h + 14

rows = [groups[:3], groups[3:]]
row_h = [max(card_need(st) for _, st in row) for row in rows]

gy = GRID_TOP
for r, row in enumerate(rows):
    rh = row_h[r]
    for c, (rname, stories) in enumerate(row):
        x = M + c * (CWID + GAP)
        d.rectangle([x, gy, x + CWID, gy + HDR], fill=INK)
        d.text((x + 9, gy + 3), rname, font=f_rh, fill=PAPER)
        cnt = f"{len(stories)} STORIES" if len(stories) > 1 else "1 STORY"
        tw = d.textlength(cnt, font=CNT)
        d.text((x + CWID - tw - 9, gy + 6), cnt, font=CNT, fill=(205, 200, 190))
        sy = gy + HDR + 7
        for i, (head, body) in enumerate(stories):
            sy = block(x + 9, sy, head, f_sh, INNER, INK, LH_H)
            sy = block(x + 9, sy + 1, body, f_sb, INNER, BODY, LH_B) + 1
            if i < len(stories) - 1:
                sy += 4
                d.line([x + 9, sy, x + CWID - 9, sy], fill=RULE, width=1)
                sy += 4
        d.rectangle([x, gy, x + CWID, gy + rh], outline=RULE, width=1)
    gy += rh + (20 if r == 0 else 0)
grid_bottom = gy
print("GRID_TOP", GRID_TOP, "row_h", row_h, "grid_bottom", grid_bottom)

# ---------------- briefs ----------------
by = grid_bottom + 16
d.text((M, by), "IN BRIEF", font=sansb(13), fill=RED)
briefs = [
    "Sooryavanshi, 15, hits 204 off 53 — fastest List A 100 and 200.",
    "IITs to add 6,000 seats in robotics, physical AI and space.",
    "Pakistan: PIA shifts UK routes to its own 777 fleet today.",
    "Brazil: Wolbachia mosquitoes cut virus infections 68%.",
    "Search on for six aboard a small plane down in the Gulf of Mexico.",
]
b_w = (CW - 14) / 2
f_bf = sans(12)
for i, b in enumerate(briefs):
    col, rowi = i % 2, i // 2
    bx = M + col * (b_w + 14)
    byy = by + 20 + rowi * 16
    block(bx, byy, b, f_bf, b_w - 8, BODY, 14)

# ---------------- day slate ----------------
ty = by + 20 + 3 * 16 + 6
d.line([M, ty, W - M, ty], fill=INK, width=2)
d.text((M, ty + 5), "WHAT'S NEXT", font=sansb(11), fill=RED)

slate = [
    ("GENEVA", "Game 3, Sindarov has white"),
    ("SAT 08:30", "Parade №100, Herald Square"),
    ("JAN 5", "Tariff comments close"),
    ("DEC", "Dhaka wage rise applies"),
    ("6 MO", "Hera studies Didymos pair"),
]
seg = CW / len(slate)
f_t1 = monob(15)
f_t2 = sans(12)
line_y = ty + 36
d.line([M + 10, line_y, W - M - 10, line_y], fill=RULE, width=1)
for i, (tm, ev) in enumerate(slate):
    cx = M + i * seg + seg / 2
    d.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=RED)
    w1 = d.textlength(tm, font=f_t1)
    d.text((cx - w1 / 2, line_y + 10), tm, font=f_t1, fill=INK)
    for j, ln in enumerate(wrap(ev, f_t2, seg - 16)[:2]):
        w2 = d.textlength(ln, font=f_t2)
        d.text((cx - w2 / 2, line_y + 29 + j * 14), ln, font=f_t2, fill=BODY)

# ---------------- footer ----------------
fy = line_y + 60
d.line([M, fy, W - M, fy], fill=INK, width=2)
foot = ("SOURCES: AP · REUTERS · BBC · THE GUARDIAN · ESA · XINHUA · USTR — "
        "EDITION OF THURSDAY 26 NOVEMBER 2026 · ONE PAGE, ONE DAY")
f_ft = sans(11)
fw = d.textlength(foot, font=f_ft)
d.text(((W - fw) / 2, fy + 8), foot, font=f_ft, fill=FAINT)
d.rectangle([0, H - 6, W, H], fill=INK)
print("slate", ty, "footer", fy, "bottom", fy + 8 + 14)

img.save("entry.png", optimize=True)
img2 = img.convert("P", palette=Image.ADAPTIVE, colors=64)
img2.save("entry.png", optimize=True)
print("size:", os.path.getsize("entry.png"))
