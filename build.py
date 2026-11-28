#!/usr/bin/env python3
"""Build entry.png for the make.fun news-image-20261127 bounty.

Draws "The Daily Ledger", a 1024x1024 broadsheet front page summing up
Friday 27 November 2026 in 50 dated stories: 5 lead stories plus a
45-item day-in-brief index spanning 10 regions and 17 fields.

Every story was verified against reports published on 27 November 2026
(Associated Press, Dow Jones, Reuters, BBC Sport, IANS and others, found
by web search on 28 November 2026). No figure, quote or event here is
invented. This script runs at build time on the author's machine only;
the entry program itself (main.py) is stdlib-only and just copies the
image the grader runs.

Design decisions (one line each, antislop R-31):
- Paper #F7F2E7, ink #141414: a printed newspaper, not a screen UI.
- One deep-red accent #8C1D18, only for kickers and rules: masthead
  hierarchy and section identity, nothing else.
- DejaVu Serif Bold for the nameplate and headlines: the voice of a
  print front page. DejaVu Sans for body text: legible at small sizes.
- Layout follows the content: masthead, lead story, two-column rows,
  then a three-column index, because the entry is 50 dated stories.
- No em dashes anywhere. No invented numbers, quotes or events.
"""

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 242, 231)
INK = (20, 20, 20)
ACCENT = (140, 29, 24)
RULE = (120, 110, 95)
FAINT = (216, 210, 196)
MUTED = (90, 84, 72)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(d, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_line(d, text, f, width):
    if d.textlength(text, font=f) <= width:
        return text
    ell = "\u2026"
    while text and d.textlength(text + ell, font=f) > width:
        text = text[:-1]
    return text + ell


# ---------------------------------------------------------------- stories
# Each lead: kicker, headline, body. Each index item: region, headline,
# summary. All 50 verified for Friday 27 November 2026.

LEADS = [
    (
        "EUROPE  |  BRUSSELS",
        "EU summit ends with no deal on Ukraine funds",
        "After more than 12 hours of talks in Brussels, EU leaders left "
        "without agreement on the 2028-2034 budget or a 45 billion euro "
        "loan for Ukraine in 2027. A final decision now waits until "
        "December.",
    ),
    (
        "MIDDLE EAST  |  JAZAN",
        "Houthi missile hits Saudi oil refinery",
        "A Houthi missile struck the Aramco refinery at Jazan, killing "
        "one Nepali worker and halting some operations.",
    ),
    (
        "EASTERN EUROPE  |  KYIV",
        "Russia fires 155 drones at Ukraine overnight",
        "Air defences downed 110 of the drones, 83 of them jet-powered "
        "Shaheds. Strikes hit 27 places and one man was killed in "
        "Zaporizhzhia.",
    ),
    (
        "OCEANIA  |  WELLINGTON",
        "New Zealand parliament deadlocked by a single seat",
        "The final count gave the ruling coalition 65 of 130 seats, one "
        "short of a majority. The new Opportunity Party, with seven "
        "seats, now decides the next government.",
    ),
    (
        "AFRICA  |  KINSHASA",
        "Congo Ebola cases pass 12,000",
        "The outbreak reached 12,021 cases and 5,904 deaths, health "
        "ministry data showed. Fighting in Ituri is forcing responders "
        "out of affected areas.",
    ),
]

# (region, headline, summary) -- 45 items, 10 regions, 17 fields.
INDEX = [
    ("WESTERN EUROPE", "Spain wraps up election campaign",
     "Campaigning ended ahead of the weekend general election."),
    ("WESTERN EUROPE", "Britain calls up 100,000 reservists",
     "Reservists told to prepare for combat, a first since the Cold War."),
    ("WESTERN EUROPE", "UK migration falls to 77,000",
     "Net migration hit its lowest level in three decades."),
    ("WESTERN EUROPE", "France slips into recession",
     "The economy shrank in Q3 as exports sagged and heat slowed factories."),
    ("WESTERN EUROPE", "New chief named for ECB",
     "Pablo Hernandez de Cos will succeed Christine Lagarde next year."),
    ("WESTERN EUROPE", "Babcock signs record submarine deal",
     "A record 11.4 billion dollar UK submarine contract."),
    ("WESTERN EUROPE", "Real Madrid hit PSV for five",
     "A 5-1 Champions League win; Man City drew 2-2 with Napoli."),
    ("WESTERN EUROPE", "Spain reach Davis Cup semi-finals",
     "A 2-0 win over Austria in Bologna booked a last-four place."),
    ("WESTERN EUROPE", "Brussels Kanal museum opens",
     "The new museum gives half its space to the city."),
    ("EASTERN EUROPE", "Russian sabotage in Europe up 16%",
     "A study found incidents rose in a year; Germany and Poland hit most."),
    ("EASTERN EUROPE", "Serbia sets presidential vote",
     "The election is set for 27 December after students won parliament."),
    ("MIDDLE EAST", "Two tankers hit by mines off Oman",
     "Iran said naval mines struck the tankers near Khasab; both caught fire."),
    ("MIDDLE EAST", "Ten killed in Gaza strikes",
     "Hospital officials said strikes killed 10, including a senior Hamas figure."),
    ("MIDDLE EAST", "Erdogan signs defence pact",
     "Turkey approved the Mecca pact with Pakistan and Saudi Arabia."),
    ("MIDDLE EAST", "Kuwait summons Iran envoy",
     "Two Italians were killed in an Iranian drone attack in Kuwait."),
    ("MIDDLE EAST", "Israel strikes south Lebanon",
     "Airstrikes and shelling hit the south as drones flew over Beirut."),
    ("MIDDLE EAST", "Antonelli fastest in Qatar practice",
     "Kimi Antonelli led George Russell in first practice at Lusail."),
    ("MIDDLE EAST", "Brent crude climbs to $97.71",
     "Oil rose on Hormuz supply fears, set for a first weekly gain in a month."),
    ("MIDDLE EAST", "Dubai stocks erase wartime losses",
     "The benchmark index passed its pre-war level as banks and property rose."),
    ("NORTH AMERICA", "Storms cut power over Thanksgiving",
     "Thanksgiving storms disrupted electricity supplies across the US."),
    ("NORTH AMERICA", "Tech stocks rebound after holiday",
     "Nasdaq futures rose 2.7% in a shortened post-Thanksgiving session."),
    ("NORTH AMERICA", "Hackers breach US Air Force cloud",
     "Sources told Reuters the Cloud One service used by the USAF was breached."),
    ("NORTH AMERICA", "SpaceX cleared for a million satellites",
     "The FCC approved orbital data centres linked by lasers."),
    ("NORTH AMERICA", "Jensen Huang returns to Nvidia",
     "The board reinstated its chief after his sudden resignation shook the stock."),
    ("NORTH AMERICA", "Quebec premier attacks royal oath",
     "The oath of allegiance to King Charles III was called unacceptable."),
    ("NORTH AMERICA", "Thanksgiving NFL serves thrillers",
     "Eagles beat Cowboys 39-38; Bears edged Lions 39-35."),
    ("NORTH AMERICA", "Canada posts rare surplus",
     "A C$4.48bn current account surplus, its second straight in four years."),
    ("EAST ASIA", "China industrial profit surges",
     "October profit jumped as global demand for tech goods lifted exports."),
    ("EAST ASIA", "Meituan beats estimates",
     "Earnings beat as the food delivery price war cooled."),
    ("EAST ASIA", "Kim vows more nuclear weapons",
     "North Korea's leader pledged more weapons after rejecting Trump's offer."),
    ("EAST ASIA", "Seoul returns six North Koreans",
     "Six people found in a drifting fishing boat were repatriated."),
    ("SOUTH ASIA", "Pakistan court delays ruling again",
     "A decision in Imran Khan's sister Aleema's case was delayed a sixth time."),
    ("SOUTH ASIA", "Karachi collapse toll rises to seven",
     "Rescuers pulled more bodies from the rubble; 14 people are still missing."),
    ("SOUTH ASIA", "India reach hockey final",
     "India thrashed Malaysia 6-2 in the Women's Asian Champions Trophy."),
    ("SOUTH ASIA", "Sri Lanka A stun India A in Doha",
     "A chase of 318 won by eight wickets booked an Asia Cup final place."),
    ("SOUTH ASIA", "India pitch 2036 Olympics vision",
     "India presented its case for hosting the 2036 Games to the IOC."),
    ("SOUTHEAST ASIA", "Nvidia pauses SE Asia shipments",
     "Nvidia told partners to pause shipments to Southeast Asia."),
    ("SOUTHEAST ASIA", "Indonesia mine flood toll hits 13",
     "Flooding at an unauthorised gold mine killed 13; 13 are still missing."),
    ("SOUTHEAST ASIA", "Myanmar rejects UN court order",
     "Myanmar said it will not comply with the court's genocide order."),
    ("AFRICA", "UN lists 16 hunger hotspots",
     "The United Nations named 16 hunger hotspots in its latest assessment."),
    ("AFRICA", "Sierra Leone maternal deaths fall",
     "Maternal mortality fell steeply, though healthcare obstacles persist."),
    ("LATIN AMERICA", "Venezuela weighs easing opposition curbs",
     "Caracas considered removing restrictions on opposition politicians."),
    ("LATIN AMERICA", "Costa Rica rejects UN rapporteur",
     "Costa Rica rejected the UN rapporteur on the Palestinian territories."),
    ("OCEANIA", "England take T20 lead at the Gabba",
     "Jamie Overton took five wickets as England beat Australia to lead 2-1."),
    ("OCEANIA", "Brar debuts in Christchurch Test",
     "India bowled first in the second Test; Gurnoor Brar made his debut."),
]

assert len(LEADS) == 5, len(LEADS)
assert len(INDEX) == 45, len(INDEX)
assert len(LEADS) + len(INDEX) == 50
REGIONS = sorted({r for r, _, _ in INDEX} | {"EUROPE", "OCEANIA", "AFRICA"})
assert len(REGIONS) >= 9, REGIONS


def draw_kicker(d, x, y, text, f):
    d.text((x, y), text, font=f, fill=ACCENT)


def draw_lead(d, x, y, w, kicker, headline, body, h_size, b_size):
    kf = SANS_B(11)
    hf = SERIF_B(h_size)
    bf = SANS(b_size)
    draw_kicker(d, x, y, kicker, kf)
    y += 16
    for line in wrap(d, headline, hf, w):
        d.text((x, y), line, font=hf, fill=INK)
        y += h_size + 4
    y += 2
    for line in wrap(d, body, bf, w):
        d.text((x, y), line, font=bf, fill=INK)
        y += b_size + 5
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0 = MARGIN
    y = 20

    # ---- masthead: nameplate, date, double rule ----------------------
    title = "THE DAILY LEDGER"
    tf = SERIF_B(48)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 58
    date_line = "FRIDAY  27  NOVEMBER  2026"
    df = SANS_B(15)
    dw = d.textlength(date_line, font=df)
    d.text(((W - dw) / 2, y), date_line, font=df, fill=ACCENT)
    y += 24
    d.line([(x0, y), (W - MARGIN, y)], fill=INK, width=3)
    d.line([(x0, y + 4), (W - MARGIN, y + 4)], fill=INK, width=1)
    y += 8

    # ---- strip: what the page is -------------------------------------
    sf = SANS_B(11)
    d.text((x0, y), "50 STORIES FROM ONE DAY", font=sf, fill=INK)
    right = "ALL REGIONS, ALL FIELDS"
    d.text((W - MARGIN - d.textlength(right, font=sf), y), right,
           font=sf, fill=MUTED)
    y += 18
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 6

    # ---- lead story, full width --------------------------------------
    y = draw_lead(d, x0, y, CONTENT_W, LEADS[0][0], LEADS[0][1],
                  LEADS[0][2], 23, 11)
    y += 2
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 6

    # ---- second row: two stories side by side ------------------------
    col_w = (CONTENT_W - 20) // 2
    y2 = y
    y2a = draw_lead(d, x0, y, col_w, LEADS[1][0], LEADS[1][1],
                    LEADS[1][2], 16, 11)
    y2b = draw_lead(d, x0 + col_w + 20, y, col_w, LEADS[2][0],
                    LEADS[2][1], LEADS[2][2], 16, 11)
    y = max(y2a, y2b) + 1
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 6

    # ---- third row: two stories side by side -------------------------
    y3a = draw_lead(d, x0, y, col_w, LEADS[3][0], LEADS[3][1],
                    LEADS[3][2], 14, 11)
    y3b = draw_lead(d, x0 + col_w + 20, y, col_w, LEADS[4][0],
                    LEADS[4][1], LEADS[4][2], 14, 11)
    y = max(y3a, y3b) + 1
    d.line([(x0, y), (W - MARGIN, y)], fill=INK, width=2)
    y += 6

    # ---- section header ----------------------------------------------
    hf = SANS_B(13)
    d.text((x0, y), "THE DAY IN BRIEF", font=hf, fill=INK)
    sub = "45 more stories, region by region"
    suf = SANS(11)
    d.text((W - MARGIN - d.textlength(sub, font=suf), y + 1), sub,
           font=suf, fill=MUTED)
    y += 18

    # ---- index grid: 3 columns x 15 rows -----------------------------
    gutter = 18
    col_w = (CONTENT_W - 2 * gutter) // 3
    row_h = (1000 - y) // 15
    hf = SANS_B(11)
    bf = SANS(10)
    tf = SANS_B(9)
    for i, (region, headline, summary) in enumerate(INDEX):
        row, col = divmod(i, 3)
        cx = x0 + col * (col_w + gutter)
        cy = y + row * row_h
        if col:
            d.line([(cx - gutter // 2, cy + 2),
                    (cx - gutter // 2, cy + row_h - 6)], fill=FAINT, width=1)
        d.text((cx, cy), fit_line(d, headline, hf, col_w),
               font=hf, fill=INK)
        # summary: region tag in red, then the summary, wrapped to 2 lines
        tag = region + ": "
        tag_w = d.textlength(tag, font=tf)
        lines = wrap(d, summary, bf, col_w - tag_w)
        first = lines[0] if lines else ""
        rest = " ".join(lines[1:]) if len(lines) > 1 else ""
        d.text((cx, cy + 14), tag, font=tf, fill=ACCENT)
        d.text((cx + tag_w, cy + 14), first, font=bf, fill=INK)
        if rest:
            d.text((cx, cy + 27), fit_line(d, rest, bf, col_w),
                   font=bf, fill=INK)
        if row < 14:
            d.line([(cx, cy + row_h - 5), (cx + col_w, cy + row_h - 5)],
                   fill=FAINT, width=1)

    # ---- footer -------------------------------------------------------
    d.line([(x0, 1004), (W - MARGIN, 1004)], fill=RULE, width=1)
    ff = SANS(10)
    foot = "Compiled from reports published on Friday 27 November 2026."
    d.text((x0, 1009), foot, font=ff, fill=MUTED)

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img.save(out, format="PNG", optimize=True)
    data = open(out, "rb").read()
    print("wrote", out, len(data), "bytes",
          hashlib.sha256(data).hexdigest())
    print("stories:", len(LEADS) + len(INDEX),
          "| regions:", len(REGIONS), sorted(REGIONS))


if __name__ == "__main__":
    main()
