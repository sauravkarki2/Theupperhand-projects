# WCAG 2.x contrast ratio: (L1 + 0.05) / (L2 + 0.05), relative luminance from sRGB.
def lum(hex_):
    h = hex_.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = out
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

C = {
    "ink": "#14213D", "paper": "#FBF8F3", "coral": "#E4572E", "teal": "#1F7A6E", "slate": "#5B6472",
    "white": "#FFFFFF", "sand": "#F1EADF", "coral-deep": "#B8401C", "mist": "#C8CEDA", "coral-soft": "#F59C7E",
}

pairs = [
    ("ink", "paper"), ("slate", "paper"), ("teal", "paper"), ("coral", "paper"), ("coral-deep", "paper"),
    ("ink", "sand"), ("slate", "sand"), ("teal", "sand"), ("coral-deep", "sand"),
    ("ink", "white"), ("slate", "white"), ("teal", "white"),
    ("white", "ink"), ("paper", "ink"), ("mist", "ink"), ("coral", "ink"), ("coral-soft", "ink"),
    ("white", "coral"), ("ink", "coral"), ("white", "coral-deep"), ("paper", "coral-deep"),
    ("white", "teal"), ("paper", "teal"),
]
for fg, bg in pairs:
    r = ratio(C[fg], C[bg])
    print(f"{fg:11} {C[fg]} on {bg:10} {C[bg]}  {r:5.2f}:1  {'PASS' if r >= 4.5 else 'FAIL'}")
