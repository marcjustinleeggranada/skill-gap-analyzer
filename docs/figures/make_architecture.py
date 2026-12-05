"""Draws docs/figures/architecture.png: black and white, flowing top to bottom."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT = Path(__file__).with_name("architecture.png")

# (title, detail lines) for the main column, top to bottom
STEPS = [
    ("Streamlit screen (input)", "Skills picked from the list of 112,\nplus typed variants"),
    ("Skill Input module", "Maps typed variants to standard names\n(39 synonyms)"),
    ("Matching module", "TF-IDF vectorizer fitted on 8 role documents;\ncosine similarity; top 3 roles"),
    ("Skill Gap module", "Missing skills per role,\nheaviest TF-IDF weight first"),
    ("Streamlit screen (output)", "3 roles, their scores,\nmatched and missing skills"),
]
SIDE = ("Role profiles", "240 role-skill\nrows")

W, H = 6.5, 7.2
BOX_W, BOX_H, GAP = 4.0, 0.95, 0.38
X0 = 0.25
FONT = "DejaVu Serif"

fig, ax = plt.subplots(figsize=(W, H))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


def box(x, y, w, h, title, detail):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, edgecolor="black", linewidth=1.2))
    ax.text(x + w / 2, y + h - 0.2, title, ha="center", va="center",
            fontsize=10.5, fontweight="bold", family=FONT, color="black")
    ax.text(x + w / 2, y + (h - 0.34) / 2, detail, ha="center", va="center",
            fontsize=9, family=FONT, color="black", linespacing=1.25)


def arrow(p, q):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14,
                                 color="black", linewidth=1.2, shrinkA=0, shrinkB=0))


top = H - 0.2
ys = []
for i, (title, detail) in enumerate(STEPS):
    y = top - BOX_H - i * (BOX_H + GAP)
    ys.append(y)
    box(X0, y, BOX_W, BOX_H, title, detail)
    if i:
        arrow((X0 + BOX_W / 2, ys[i - 1]), (X0 + BOX_W / 2, y + BOX_H))

# Role profiles feed the Matching module from the side
sx, sw = X0 + BOX_W + 0.45, 1.55
box(sx, ys[2], sw, BOX_H, *SIDE)
arrow((sx, ys[2] + BOX_H / 2), (X0 + BOX_W, ys[2] + BOX_H / 2))

ax.set_ylim(ys[-1] - 0.15, H)
fig.savefig(OUT, dpi=300, bbox_inches="tight", pad_inches=0.08, facecolor="white")
print(OUT)
