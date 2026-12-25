"""Central design system for the NCTB H.Math deck system.

Colours, fonts and geometry follow the project brief. All decks are 16:9
(13.333 x 7.5 inches).
"""

from pptx.util import Inches, Pt, Emu

# ---- geometry -------------------------------------------------------------
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# ---- colour palette (RGB hex strings) -------------------------------------
CANVAS = "F8FAFC"
HEADER = "0F172A"
ROYAL = "2563EB"
CYAN = "22C7D6"
WHITE = "FFFFFF"
TEXT = "1E293B"
BORDER = "CBD5E1"
GOLD = "F59E0B"
GREEN_BG = "ECFDF5"
GREEN = "047857"
RED_BG = "FEF2F2"
RED = "B91C1C"
MUTED = "64748B"
SOFT = "E2E8F0"

FONTS = {
    "bn": "Noto Sans Bengali",
    "en": "Arial",
}

FONT_FALLBACK = {
    "bn": ["Nirmala UI", "Kalpurush", "Noto Sans Bengali"],
    "en": ["Arial", "Calibri", "Aptos"],
}

# ---- type scale (points) --------------------------------------------------
SIZE = {
    "cover": 40,
    "h1": 30,
    "h2": 22,
    "h3": 18,
    "body": 16,
    "small": 13,
    "tiny": 11,
    "step": 17,
}

NAV_H = Inches(0.5)
CONTENT_TOP = Inches(1.35)
CONTENT_BOTTOM = Inches(6.75)
