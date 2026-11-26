#!/usr/bin/env python3
"""Broadsheet renderer for the 26 November 2026 world-news front page.

Design-time tool: PIL paints the 1024x1024 sheet and palette-quantises it.
The graded runtime (main.py) only copies the committed entry.png onward.
"""
from os import path
from PIL import Image, ImageDraw
from PIL import ImageFont

# sheet metrics
SIDE = 1024
PAGE = Image.new("RGB", (SIDE, SIDE), (242, 238, 228))
PEN = ImageDraw.Draw(PAGE)

# newsprint palette
SNOW = (242, 238, 228)
SOOT = (24, 23, 26)
ASH = (120, 114, 104)
WIRE = (168, 160, 148)
SCARLET = (146, 26, 26)
CARD_BG = (233, 228, 216)
SLATE = (58, 56, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
FAMILY = {
    "serif-b": "DejaVuSerif-Bold.ttf",
    "serif": "DejaVuSerif.ttf",
    "sans": "DejaVuSans.ttf",
    "sans-b": "DejaVuSans-Bold.ttf",
    "mono-b": "DejaVuSansMono-Bold.ttf",
}

def face(key, px):
    return ImageFont.truetype(FONT_DIR + FAMILY[key], px)

GUTTER = 34
SPAN = SIDE - 2 * GUTTER

def flow(text, type_face, box):
    pieces, buf = [], ""
    for token in text.split():
        probe = (buf + " " + token).strip()
        if PEN.textlength(probe, font=type_face) <= box:
            buf = probe
        else:
            if buf:
                pieces.append(buf)
            buf = token
    if buf:
        pieces.append(buf)
    return pieces

def pour(px, py, text, type_face, box, tone, step):
    for row in flow(text, type_face, box):
        PEN.text((px, py), row, font=type_face, fill=tone)
        py += step
    return py

# ---------------- nameplate ----------------
KICK = face("sans-b", 13)
STRAP_L = "WORLD EDITION · 32 STORIES, ONE DAY"
STRAP_R = "ALL TIMES UTC · SEVEN REGIONS"
PEN.rectangle([0, 0, SIDE, 6], fill=SOOT)
PEN.text((GUTTER, 15), STRAP_L, font=KICK, fill=SCARLET)
PEN.text((SIDE - GUTTER - PEN.textlength(STRAP_R, font=KICK), 15), STRAP_R, font=KICK, fill=ASH)
PEN.line([GUTTER, 34, SIDE - GUTTER, 34], fill=SOOT, width=2)

# Thanksgiving seal, right of the nameplate
SEAL_TOP = "THANKSGIVING"
SEAL_BOTTOM = "DAY · U.S."
SEAL_FACE = face("sans-b", 13)
SEAL_W = max(PEN.textlength(SEAL_TOP, font=SEAL_FACE), PEN.textlength(SEAL_BOTTOM, font=SEAL_FACE)) + 20
SEAL_X = SIDE - GUTTER - SEAL_W
SEAL_Y = 66
PEN.rectangle([SEAL_X, SEAL_Y, SEAL_X + SEAL_W, SEAL_Y + 40], fill=SCARLET)
PEN.text((SEAL_X + (SEAL_W - PEN.textlength(SEAL_TOP, font=SEAL_FACE)) / 2, SEAL_Y + 4), SEAL_TOP, font=SEAL_FACE, fill=SNOW)
PEN.text((SEAL_X + (SEAL_W - PEN.textlength(SEAL_BOTTOM, font=SEAL_FACE)) / 2, SEAL_Y + 22), SEAL_BOTTOM, font=SEAL_FACE, fill=SNOW)

DAY_WORD = "THURSDAY"
DAY_FACE = face("sans-b", 13)
PEN.text(((SIDE - PEN.textlength(DAY_WORD, font=DAY_FACE)) / 2, 40), DAY_WORD, font=DAY_FACE, fill=SOOT)

ROOM = SEAL_X - 44 - GUTTER
MAST_TEXT = "26 NOVEMBER 2026"
MAST_FACE = face("serif-b", 72)
while PEN.textlength(MAST_TEXT, font=MAST_FACE) > ROOM:
    MAST_FACE = face("serif-b", MAST_FACE.size - 1)
MAST_W = PEN.textlength(MAST_TEXT, font=MAST_FACE)
PEN.text((GUTTER + (ROOM - MAST_W) / 2, 62), MAST_TEXT, font=MAST_FACE, fill=SOOT)
PEN.line([GUTTER, 154, SIDE - GUTTER, 154], fill=SOOT, width=2)

# ---------------- lead package ----------------
TOP = 162
PEN.text((GUTTER, TOP), "LEAD · NEW YORK · STORM", font=face("sans-b", 13), fill=SCARLET)

HEADLINE = "Macy's 100th parade postponed to Saturday"
HEAD_FACE = face("serif-b", 36)
while PEN.textlength(HEADLINE, font=HEAD_FACE) > SPAN:
    HEAD_FACE = face("serif-b", HEAD_FACE.size - 1)
PEN.text((GUTTER, TOP + 20), HEADLINE, font=HEAD_FACE, fill=SOOT)

LEAD_TEXT = ("A nor'easter with 60 mph gusts pushed the centennial"
             " parade off Thanksgiving Day for the first time"
             " in 100 years.")
TAIL_Y = pour(GUTTER, TOP + 66, LEAD_TEXT, face("sans", 14), SPAN, SOOT, 19)

# key-facts band under the lead
STRIP_Y = TAIL_Y + 8
PEN.rectangle([GUTTER, STRIP_Y, SIDE - GUTTER, STRIP_Y + 24], fill=CARD_BG, outline=WIRE, width=1)
STRIP_TEXT = ("PARADE №100  ·  GUSTS 60 MPH  ·  NEW DATE SAT NOV 28, 8:30 A.M."
              "  ·  FIRST DELAY IN A CENTURY")
STRIP_FACE = face("sans-b", 12)
PEN.text(((SIDE - PEN.textlength(STRIP_TEXT, font=STRIP_FACE)) / 2, STRIP_Y + 6), STRIP_TEXT, font=STRIP_FACE, fill=SOOT)
PEN.line([GUTTER, STRIP_Y + 36, SIDE - GUTTER, STRIP_Y + 36], fill=SOOT, width=2)

# ---------------- also leading ----------------
ALSO_Y = STRIP_Y + 46
PEN.text((GUTTER, ALSO_Y), "ALSO LEADING", font=face("sans-b", 13), fill=SCARLET)
LEADS = [
    dict(place="MUMBAI", head="India marks 18 years since 26/11", note="166 dead in 2008; Constitution Day, 77."),
    dict(place="GENEVA", head="Gukesh, Sindarov play Game 3 today", note="Title match level 1-1; Sindarov takes white."),
    dict(place="WASHINGTON", head="US proposes tariffs on 14 partners", note="China 20%; nothing in force yet."),
]
COL_W = (SPAN - 2 * 16) / 3
ALSO_HEAD_FACE = face("serif", 15)
ALSO_BODY_FACE = face("sans", 12)
CUR_X = GUTTER
for slot in LEADS:
    PEN.text((CUR_X, ALSO_Y + 19), slot["place"], font=face("sans-b", 11), fill=SCARLET)
    CUR_X_END = pour(CUR_X, ALSO_Y + 34, slot["head"], ALSO_HEAD_FACE, COL_W - 12, SOOT, 18)
    pour(CUR_X, ALSO_Y + 53, slot["note"], ALSO_BODY_FACE, COL_W - 12, SLATE, 14)
    if CUR_X > GUTTER:
        PEN.line([CUR_X - 8, ALSO_Y + 19, CUR_X - 8, ALSO_Y + 66], fill=WIRE, width=1)
    CUR_X += COL_W + 16
PEN.line([GUTTER, ALSO_Y + 72, SIDE - GUTTER, ALSO_Y + 72], fill=SOOT, width=2)
GRID_Y = ALSO_Y + 80

# ---------------- region cards ----------------
HGAP = 12
CELL_W = (SPAN - 2 * HGAP) // 3
TEXT_W = CELL_W - 18
TAB_FACE = face("sans-b", 15)
CARD_HEAD_FACE = face("serif", 16)
CARD_BODY_FACE = face("sans", 12)
HEAD_LEAD, BODY_LEAD = 18, 14
TAB_H = 22
COUNT_FACE = face("sans-b", 10)

CARDS = {
    "AMERICAS": [
        "Colombia frees 20 hostages|Cartagena siege over; 1 gunman dead, 4 held.",
        "Nvidia sell-off sinks Wall St|Nvidia −4%, Nasdaq −0.6%, VIX near 28.",
        "Army blows up 5 t of explosives|Iowa depot: unstable lead stockpile destroyed.",
        "Jobless claims fall to 187,000|Big weekly drop, far below forecasts.",
    ],
    "EUROPE": [
        "Russian strikes cut 5 regions|Zaporizhzhia NPP: 17th outage; 5 dead.",
        "Ukraine downs drone with laser|Blysk laser's world-first kill of a Geran.",
        "Russian war dead near 500,000|Hacked records: 490,334 soldiers, BBC says.",
        "EU quotas on Chinese cars|Brussels warns of \"serious injury\" to industry.",
    ],
    "MIDDLE EAST": [
        "Houthis claim Ras Tanura hit|Fires at refinery; Saudis downed 4 drones.",
        "Two tankers hit mines at Hormuz|IRGC: ships burned on unauthorised route.",
        "Hamas security chief killed|Al-Shati camp: chief, wife, 2 daughters killed.",
        "Gaza UN sackings unfounded|Tribunal: unproven Israeli allegations.",
    ],
    "ASIA": [
        "Bangladesh garment wage +36%|Tk17,000 from December, up from Tk12,500.",
        "First Pakistani in orbit|Shenzhou-24 docks in 3.5 hrs; Zeeshan Ali, 40.",
        "Xi probes hit Shanghai chief|Politburo's Chen Jining; no details given.",
        "Malaysia sues Google for RM600m|74,703 YouTube reports went unanswered.",
    ],
    "AFRICA": [
        "Cairo tanker fire kills 31|Ring Road blaze chars two dozen cars; 21 hurt.",
        "Sudan drone strikes kill 19|RSF hits Blue Nile; six women among dead.",
        "Elephant kills Swiss tourist|Herd charges six hikers on Mount Cameroon.",
        "Coalition strikes Hodeidah|Jets hit the port after Houthi attacks.",
    ],
    "OCEANIA · WORLD": [
        "Solomon Is. signs Australia pact|A$740m over 10 years; treaty bans foreign bases on its soil.",
        "Saudi national jailed 45 years|Sentence handed down by an Iraqi court, wire reports say.",
        "Hera reveals DART crater|Images show the impact scar is nearly as wide as the asteroid.",
    ],
}

def cell_height(items):
    tally = TAB_H + 6
    last = len(items) - 1
    for k, pair in enumerate(items):
        head_txt, body_txt = pair.split("|", 1)
        tally += len(flow(head_txt, CARD_HEAD_FACE, TEXT_W)) * HEAD_LEAD
        tally += len(flow(body_txt, CARD_BODY_FACE, TEXT_W)) * BODY_LEAD
        if k < last:
            tally += 8
    return tally + 14

BANDS = [list(CARDS)[0:3], list(CARDS)[3:6]]
BAND_H = [max(cell_height(CARDS[place]) for place in band) for band in BANDS]

ROW_Y = GRID_Y
for bi, band in enumerate(BANDS):
    band_h = BAND_H[bi]
    for ci, place in enumerate(band):
        items = CARDS[place]
        CELL_X = GUTTER + ci * (CELL_W + HGAP)
        PEN.rectangle([CELL_X, ROW_Y, CELL_X + CELL_W, ROW_Y + TAB_H], fill=SOOT)
        PEN.text((CELL_X + 9, ROW_Y + 3), place, font=TAB_FACE, fill=SNOW)
        BADGE = f"{len(items)} STORIES" if len(items) > 1 else "1 STORY"
        BADGE_W = PEN.textlength(BADGE, font=COUNT_FACE)
        PEN.text((CELL_X + CELL_W - BADGE_W - 9, ROW_Y + 6), BADGE, font=COUNT_FACE, fill=(205, 200, 190))
        ITEM_Y = ROW_Y + TAB_H + 7
        for k, pair in enumerate(items):
            head_txt, body_txt = pair.split("|", 1)
            ITEM_Y = pour(CELL_X + 9, ITEM_Y, head_txt, CARD_HEAD_FACE, TEXT_W, SOOT, HEAD_LEAD)
            ITEM_Y = pour(CELL_X + 9, ITEM_Y + 1, body_txt, CARD_BODY_FACE, TEXT_W, SLATE, BODY_LEAD) + 1
            if k < len(items) - 1:
                ITEM_Y += 4
                PEN.line([CELL_X + 9, ITEM_Y, CELL_X + CELL_W - 9, ITEM_Y], fill=WIRE, width=1)
                ITEM_Y += 4
        PEN.rectangle([CELL_X, ROW_Y, CELL_X + CELL_W, ROW_Y + band_h], outline=WIRE, width=1)
    ROW_Y += band_h + (20 if bi == 0 else 0)
GRID_END = ROW_Y
print("cards:", GRID_Y, BAND_H, GRID_END)

# ---------------- in brief ----------------
BRIEF_Y = GRID_END + 16
PEN.text((GUTTER, BRIEF_Y), "IN BRIEF", font=face("sans-b", 13), fill=SCARLET)
SHORTS = (
    "Sooryavanshi, 15, hits 204 off 53 — fastest List A 100 and 200.|"
    "IITs to add 6,000 seats in robotics, physical AI and space.|"
    "Pakistan: PIA shifts UK routes to its own 777 fleet today.|"
    "Brazil: Wolbachia mosquitoes cut virus infections 68%.|"
    "Search on for six aboard a small plane down in the Gulf of Mexico."
).split("|")
HALF = (SPAN - 14) / 2
SHORT_FACE = face("sans", 12)
for idx, note in enumerate(SHORTS):
    side, band_no = idx % 2, idx // 2
    SHORT_X = GUTTER + side * (HALF + 14)
    SHORT_Y = BRIEF_Y + 20 + band_no * 16
    pour(SHORT_X, SHORT_Y, note, SHORT_FACE, HALF - 8, SLATE, 14)

# ---------------- what's next ----------------
NEXT_Y = BRIEF_Y + 20 + 3 * 16 + 6
PEN.line([GUTTER, NEXT_Y, SIDE - GUTTER, NEXT_Y], fill=SOOT, width=2)
PEN.text((GUTTER, NEXT_Y + 5), "WHAT'S NEXT", font=face("sans-b", 11), fill=SCARLET)

AGENDA = [
    dict(at="GENEVA", what="Game 3, Sindarov has white"),
    dict(at="SAT 08:30", what="Parade №100, Herald Square"),
    dict(at="JAN 5", what="Tariff comments close"),
    dict(at="DEC", what="Dhaka wage rise applies"),
    dict(at="6 MO", what="Hera studies Didymos pair"),
]
SLOT = SPAN / len(AGENDA)
TIME_FACE = face("mono-b", 15)
EVENT_FACE = face("sans", 12)
AXIS_Y = NEXT_Y + 36
PEN.line([GUTTER + 10, AXIS_Y, SIDE - GUTTER - 10, AXIS_Y], fill=WIRE, width=1)
for k, step in enumerate(AGENDA):
    NODE_X = GUTTER + k * SLOT + SLOT / 2
    PEN.ellipse([NODE_X - 4, AXIS_Y - 4, NODE_X + 4, AXIS_Y + 4], fill=SCARLET)
    TIME_W = PEN.textlength(step["at"], font=TIME_FACE)
    PEN.text((NODE_X - TIME_W / 2, AXIS_Y + 10), step["at"], font=TIME_FACE, fill=SOOT)
    for j, row in enumerate(flow(step["what"], EVENT_FACE, SLOT - 16)[:2]):
        EV_W = PEN.textlength(row, font=EVENT_FACE)
        PEN.text((NODE_X - EV_W / 2, AXIS_Y + 29 + j * 14), row, font=EVENT_FACE, fill=SLATE)

# ---------------- colophon ----------------
FOOT_Y = AXIS_Y + 60
PEN.line([GUTTER, FOOT_Y, SIDE - GUTTER, FOOT_Y], fill=SOOT, width=2)
COLOPHON = (
    "SOURCES: AP · REUTERS · BBC · THE GUARDIAN ·"
    " ESA · XINHUA · USTR — EDITION OF"
    " THURSDAY 26 NOVEMBER 2026 · ONE PAGE, ONE DAY"
)
FOOT_FACE = face("sans", 11)
FOOT_W = PEN.textlength(COLOPHON, font=FOOT_FACE)
PEN.text(((SIDE - FOOT_W) / 2, FOOT_Y + 8), COLOPHON, font=FOOT_FACE, fill=ASH)
PEN.rectangle([0, SIDE - 6, SIDE, SIDE], fill=SOOT)
print("slate:", NEXT_Y, "footer:", FOOT_Y, "sheet bottom:", FOOT_Y + 22)

PAGE.save("entry.png", optimize=True)
INDEXED = PAGE.convert("P", palette=Image.ADAPTIVE, colors=64)
INDEXED.save("entry.png", optimize=True)
print("bytes:", path.getsize("entry.png"))
