"""Generate docs/figures/system_model.svg from the scenario parameters in docs/01_problem_setup.md.

The scene is drawn to scale (same metres-per-pixel on both axes, so angles are true).
The array itself is drawn schematically, because its real aperture is only 45 mm.
"""

from pathlib import Path

import numpy as np

# ---------------------------------------------------------------- scenario
BS = (0.0, 75.0)
USERS = [(50.0, 0.0), (75.0, 0.0), (100.0, 0.0), (150.0, 0.0)]
TARGET = (100.0, 50.0)
TILT_DEG = 35.0
N_ELEM = 10

# ---------------------------------------------------------------- layout
W, H = 1120, 650
X0, Y0 = 120, 550      # pixel position of (0 m, 0 m)
S = 4.0                # pixels per metre
FONT = "Helvetica, Arial, sans-serif"

C_TEXT = "#1f2328"
C_MUTED = "#57606a"
C_GRID = "#d0d7de"
C_COMM = "#534AB7"
C_SENSE = "#0F6E56"
C_BROAD = "#D85A30"


def px(p):
    return X0 + p[0] * S, Y0 - p[1] * S


def ray(origin, deg_below_horizontal, r):
    a = np.radians(deg_below_horizontal)
    return origin[0] + r * np.cos(a), origin[1] + r * np.sin(a)


def below_horizontal(p):
    dx, dy = p[0] - BS[0], p[1] - BS[1]
    return -np.degrees(np.arctan2(dy, dx))


def text(x, y, s, size=14, anchor="start", color=C_TEXT, weight="normal", italic=False):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}" font-weight="{weight}"{style}>{s}</text>')


def sub(base, s, size=14):
    """Base symbol with a subscript, using dy shifts (renders the same in every browser)."""
    return f'{base}<tspan dy="4" font-size="{int(size * 0.72)}">{s}</tspan><tspan dy="-4"></tspan>'


def line(p, q, color, width=1.5, dash=None, marker=None, opacity=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
            f'stroke="{color}" stroke-width="{width}"{d}{m} opacity="{opacity}"/>')


def arc(center, r, a0, a1, color, width=1.2):
    """Arc from a0 to a1 (degrees below horizontal, screen clockwise)."""
    p, q = ray(center, a0, r), ray(center, a1, r)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f} A{r} {r} 0 {large} {sweep} {q[0]:.1f} {q[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{width}"/>')


def build():
    out = []
    bs = px(BS)
    users = [px(u) for u in USERS]
    tgt = px(TARGET)
    phi_t = below_horizontal(TARGET)
    phis = [below_horizontal(u) for u in USERS]

    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
               f'viewBox="0 0 {W} {H}" font-family="{FONT}">')
    out.append('<title>ISAC system model: 2D scene with a downtilted ULA</title>')
    out.append('<defs>'
               f'<marker id="ac" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{C_COMM}"/></marker>'
               f'<marker id="as" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{C_SENSE}"/></marker>'
               f'<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{C_MUTED}"/></marker>'
               '</defs>')
    out.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="#ffffff" stroke="{C_GRID}"/>')

    # title
    out.append(text(40, 44, "System model: 2D ISAC scene (vertical slice, drawn to scale)", 20, weight="bold"))
    out.append(text(40, 68, "Monostatic BS serves 4 ground users and senses 1 drone. "
                            "The array is drawn schematically (real aperture 4.5λ = 45 mm).", 13, color=C_MUTED))

    # axes
    yaxis_x = 60
    out.append(line((yaxis_x, Y0), (yaxis_x, Y0 - 85 * S), C_MUTED, 1, marker="ag"))
    for h in (0, 25, 50, 75):
        y = Y0 - h * S
        out.append(line((yaxis_x - 4, y), (yaxis_x, y), C_MUTED, 1))
        out.append(text(yaxis_x - 8, y + 4, str(h), 12, "end", C_MUTED))
    out.append(text(yaxis_x - 8, Y0 - 85 * S - 10, "y: height (m)", 12, "start", C_MUTED))
    out.append(text(X0 + 82 * S, Y0 + 76, "x: ground distance (m)", 12, "middle", C_MUTED))
    for xm in (0, 50, 100, 150):
        x = X0 + xm * S
        out.append(text(x, Y0 + 52, str(xm), 12, "middle", C_MUTED))

    # ground with hatching
    out.append(line((yaxis_x, Y0), (X0 + 165 * S, Y0), C_TEXT, 1.5))
    for x in range(yaxis_x + 4, int(X0 + 165 * S), 12):
        out.append(line((x, Y0 + 1), (x - 7, Y0 + 8), C_MUTED, 0.8))

    # mast
    out.append(f'<rect x="{bs[0]-3:.1f}" y="{bs[1]:.1f}" width="6" height="{Y0-bs[1]:.1f}" fill="#8c959f"/>')

    # horizontal and vertical references at the BS
    out.append(line(bs, (bs[0] + 300, bs[1]), C_MUTED, 1, dash="2 4"))
    out.append(line(bs, (bs[0], bs[1] - 80), C_MUTED, 1, dash="2 4"))

    # broadside ray
    out.append(line(bs, ray(bs, TILT_DEG, 360), C_BROAD, 1.6, dash="7 5"))

    # communication links
    for u in users:
        out.append(line(bs, (u[0], u[1] - 8), C_COMM, 1.4, marker="ac"))

    # sensing probe and echo (two parallel rays)
    a = np.radians(phi_t)
    nrm = (-np.sin(a), np.cos(a))
    off = 4
    p0 = (bs[0] - nrm[0] * off, bs[1] - nrm[1] * off)
    p1 = (tgt[0] - nrm[0] * off - np.cos(a) * 10, tgt[1] - nrm[1] * off - np.sin(a) * 10)
    out.append(line(p0, p1, C_SENSE, 1.6, marker="as"))
    e0 = (tgt[0] + nrm[0] * off - np.cos(a) * 10, tgt[1] + nrm[1] * off - np.sin(a) * 10)
    e1 = (bs[0] + nrm[0] * off + np.cos(a) * 6, bs[1] + nrm[1] * off + np.sin(a) * 6)
    out.append(line(e0, e1, C_SENSE, 1.6, dash="5 4", marker="as"))

    # array: elements along e = [sin d, cos d] (screen: up and to the right)
    ex, ey = np.sin(np.radians(TILT_DEG)), -np.cos(np.radians(TILT_DEG))
    spacing = 7.5
    for n in range(N_ELEM):
        cx, cy = bs[0] + n * spacing * ex, bs[1] + n * spacing * ey
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.8" fill="{C_TEXT}"/>')
    # right-angle mark between array axis and broadside
    bx, by = np.cos(np.radians(TILT_DEG)), np.sin(np.radians(TILT_DEG))
    k = 11
    pa = (bs[0] + k * ex, bs[1] + k * ey)
    pb = (bs[0] + k * ex + k * bx, bs[1] + k * ey + k * by)
    pc = (bs[0] + k * bx, bs[1] + k * by)
    out.append(f'<path d="M{pa[0]:.1f} {pa[1]:.1f} L{pb[0]:.1f} {pb[1]:.1f} L{pc[0]:.1f} {pc[1]:.1f}" '
               f'fill="none" stroke="{C_BROAD}" stroke-width="1"/>')

    # delta arc between vertical and array axis
    out.append(arc(bs, 46, -90, -90 + TILT_DEG, C_BROAD))
    lab = ray(bs, -90 + TILT_DEG / 2, 60)
    out.append(text(lab[0], lab[1] + 4, "δ", 15, "middle", C_BROAD, italic=True))

    # delta arc between horizontal and broadside (same angle)
    out.append(arc(bs, 285, 0, TILT_DEG, C_BROAD, 1))
    lab = ray(bs, 5, 296)
    out.append(text(lab[0], lab[1] + 6, "δ = 35°", 13, "start", C_BROAD, italic=False))

    # phi_T arc (horizontal to target)
    out.append(arc(bs, 225, 0, phi_t, C_SENSE))
    lab = ray(bs, phi_t / 2, 240)
    out.append(text(lab[0], lab[1] + 5, sub("φ", "T", 15), 15, "start", C_SENSE, italic=True))

    # theta_T arc (broadside to target)
    out.append(arc(bs, 150, phi_t, TILT_DEG, C_SENSE))
    lab = ray(bs, 20, 172)
    out.append(text(lab[0], lab[1] + 5, sub("θ", "T", 15), 15, "middle", C_SENSE, italic=True))

    # BS label
    out.append(text(bs[0] + 62, bs[1] - 52, "BS (0, 75)", 13, "start", C_TEXT, weight="bold"))
    out.append(text(bs[0] + 62, bs[1] - 35, "10-element ULA, axis tilted δ from vertical", 12, "start", C_MUTED))

    # channel labels h_k
    h_pos = [(-9, 0, "end"), (-9, 0, "end"), (-9, 0, "end"), (0, -14, "middle")]
    for i, (u, (dx, dy, anc)) in enumerate(zip(users, h_pos)):
        t = 0.84
        x = bs[0] + t * (u[0] - bs[0]) + dx
        y = bs[1] + t * (u[1] - bs[1]) + dy
        out.append(text(x, y, sub("h", str(i + 1), 15), 15, anc, C_COMM, italic=True))

    # user markers and labels
    for i, (u, um) in enumerate(zip(users, USERS)):
        out.append(f'<rect x="{u[0]-6:.1f}" y="{u[1]-8:.1f}" width="12" height="8" rx="1.5" fill="{C_COMM}"/>')
        out.append(text(u[0], u[1] + 28, f"U{i + 1}", 13, "middle", C_COMM, weight="bold"))

    # target marker and labels
    out.append(f'<circle cx="{tgt[0]:.1f}" cy="{tgt[1]:.1f}" r="7" fill="{C_SENSE}"/>')
    out.append(text(tgt[0] + 14, tgt[1] + 5, "Drone target (100, 50)", 13, "start", C_SENSE, weight="bold"))
    out.append(text(tgt[0] + 14, tgt[1] + 21, "reflection coefficient α, RCS σ", 12, "start", C_MUTED))

    # sensing labels
    mid = (bs[0] + 0.84 * (tgt[0] - bs[0]), bs[1] + 0.84 * (tgt[1] - bs[1]))
    out.append(text(mid[0], mid[1] - 12, "probe", 12, "middle", C_SENSE))
    out.append(text(mid[0] + 6, mid[1] + 24, "echo", 12, "middle", C_SENSE))

    # ------------------------------------------------------------ right panel
    rx = 820
    y = 108
    out.append(text(rx, y, "Legend", 14, weight="bold"))
    y += 22
    legend = [
        (C_COMM, None, "communication link to user k"),
        (C_SENSE, None, "sensing probe (BS to target)"),
        (C_SENSE, "5 4", "sensing echo (target to BS)"),
        (C_BROAD, "7 5", "array broadside"),
        (C_MUTED, "2 4", "horizontal / vertical reference"),
    ]
    for color, dash, label in legend:
        out.append(line((rx, y - 4), (rx + 30, y - 4), color, 1.8, dash=dash))
        out.append(text(rx + 40, y, label, 12, color=C_TEXT))
        y += 20

    y += 10
    out.append(text(rx, y, "Symbols", 14, weight="bold"))
    y += 22
    symbols = [
        ("δ", "downtilt: array axis from vertical,"),
        ("", "equal to broadside below horizontal"),
        (sub("φ", "k", 13), "angle below horizontal, node k"),
        (sub("θ", "k", 13), "angle from broadside (+ toward sky)"),
        (sub("h", "k", 13), "channel vector, BS to user k"),
        ("α", "target reflection coefficient"),
    ]
    for sym, desc in symbols:
        if sym:
            out.append(text(rx, y, sym, 13, color=C_TEXT, italic=True))
        out.append(text(rx + 34, y, desc, 12, color=C_TEXT))
        y += 19

    y += 12
    out.append(text(rx, y, "Geometry", 14, weight="bold"))
    y += 22
    cols = [rx, rx + 64, rx + 134, rx + 204]
    heads = ["node", sub("r", "k", 12) + " (m)", sub("φ", "k", 12), sub("θ", "k", 12)]
    for c, hd in zip(cols, heads):
        out.append(text(c, y, hd, 12, color=C_MUTED))
    y += 6
    out.append(line((rx, y), (rx + 262, y), C_GRID, 1))
    y += 16
    rows = [("U%d" % (i + 1), u) for i, u in enumerate(USERS)] + [("target", TARGET)]
    for name, p in rows:
        r = np.hypot(p[0] - BS[0], p[1] - BS[1])
        phi = below_horizontal(p)
        theta = TILT_DEG - phi
        color = C_SENSE if name == "target" else C_COMM
        vals = [name, f"{r:.1f}", f"{phi:.1f}°", f"{theta:+.1f}°"]
        for c, v in zip(cols, vals):
            out.append(text(c, y, v, 12, color=color if c == rx else C_TEXT))
        y += 18

    y += 14
    out.append(text(rx, y, "Parameters", 14, weight="bold"))
    y += 22
    params = [
        sub("f", "c", 12) + " = 30 GHz,  λ = 10 mm,  B = 100 MHz",
        sub("N", "t", 12) + " = " + sub("N", "r", 12) + " = 10,  d = λ/2",
        sub("P", "T", 12) + " = 30 dBm,  noise ≈ −87 dBm",
        "Rician user channels, perfect CSI",
    ]
    for p in params:
        out.append(text(rx, y, p, 12, color=C_TEXT))
        y += 19

    out.append("</svg>")
    return "\n".join(out)


def main():
    path = Path(__file__).resolve().parent.parent / "docs" / "figures" / "system_model.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build(), encoding="utf-8")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
