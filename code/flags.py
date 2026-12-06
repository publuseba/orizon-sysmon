import math

W, H = 30.0, 20.0


FLAG_OF = {
    "en": "gb", "ru": "ru", "uk": "ua", "bg": "bg", "sr": "rs", "sr-lat": "rs",
    "de": "de", "fr": "fr", "es": "es", "it": "it", "pt": "pt", "pt-BR": "br",
    "nl": "nl", "pl": "pl", "cs": "cz", "sv": "se", "da": "dk", "fi": "fi",
    "hu": "hu", "tr": "tr", "ca": "es", "ja": "jp", "ko": "kr",
    "zh-CN": "cn", "zh-TW": "tw",
}


def emoji(code):
    """Flag emoji (two regional-indicator letters) for a language code, or None if there is none."""
    fid = FLAG_OF.get(code, code)
    if not fid or fid == "ct" or len(fid) != 2 or not fid.isalpha():
        return None
    return "".join(chr(0x1F1E6 + ord(ch) - ord("A")) for ch in fid.upper())


def R(x, y, w, h, c):
    return ("R", x, y, w, h, c)


def P(pts, c):
    return ("P", pts, c)


def C(cx, cy, r, c):
    return ("C", cx, cy, r, c)


def A(cx, cy, r, a0, a1, c):
    return ("A", cx, cy, r, a0, a1, c)


def L(pts, w, c):
    return ("L", pts, w, c)


def star(cx, cy, ro, c, rot=-90.0, n=5, ri=None):
    """Regular n-point star; rot = direction (degrees) of the first point."""
    ri = ro * 0.382 if ri is None else ri
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180.0 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return P(pts, c)


def bar(cx, cy, length, thick, ang_deg, c):
    """Rotated rectangle centred on (cx, cy); length runs along ang_deg."""
    a = math.radians(ang_deg)
    ux, uy = math.cos(a) * length / 2, math.sin(a) * length / 2
    vx, vy = -math.sin(a) * thick / 2, math.cos(a) * thick / 2
    return P([(cx - ux - vx, cy - uy - vy), (cx + ux - vx, cy + uy - vy),
              (cx + ux + vx, cy + uy + vy), (cx - ux + vx, cy - uy + vy)], c)


def hbands(*cols):
    h = H / len(cols)
    return [R(0, i * h, W, h + 0.02, c) for i, c in enumerate(cols)]


def vbands(*cols):
    w = W / len(cols)
    return [R(i * w, 0, w + 0.02, H, c) for i, c in enumerate(cols)]


def _gb():
    blue, red, white = "#012169", "#C8102E", "#FFFFFF"
    return [R(0, 0, W, H, blue),
            L([(-3, -2), (33, 22)], 4.4, white), L([(33, -2), (-3, 22)], 4.4, white),
            L([(-3, -2), (33, 22)], 1.5, red), L([(33, -2), (-3, 22)], 1.5, red),
            R(12, 0, 6, H, white), R(0, 7, W, 6, white),
            R(13.1, 0, 3.8, H, red), R(0, 8.1, W, 3.8, red)]


def _rs():
    f = hbands("#C6363C", "#0C4076", "#FFFFFF")
    f += [R(7.4, 3.4, 5.2, 1.6, "#EDB92E"),
          P([(7.2, 5.2), (12.8, 5.2), (12.8, 11.2), (10, 14.6), (7.2, 11.2)], "#C6363C"),
          R(9.55, 5.9, 0.9, 6.6, "#FFFFFF"), R(8.0, 7.9, 4.0, 0.9, "#FFFFFF")]
    return f


def _es():
    return [R(0, 0, W, H, "#AA151B"), R(0, 5, W, 10, "#F1BF00"),
            P([(7.4, 7.4), (11.8, 7.4), (11.8, 11.2), (9.6, 13.0), (7.4, 11.2)], "#AD1519"),
            P([(8.2, 8.2), (11.0, 8.2), (11.0, 10.9), (9.6, 12.0), (8.2, 10.9)], "#F1BF00")]


def _pt():
    return [R(0, 0, 12, H, "#006600"), R(12, 0, 18, H, "#FF0000"),
            C(12, 10, 3.9, "#FFE000"), C(12, 10, 3.2, "#DA291C"),
            P([(10, 7.9), (14, 7.9), (14, 11.1), (12, 13.1), (10, 11.1)], "#FFFFFF"),
            P([(10.8, 8.7), (13.2, 8.7), (13.2, 10.8), (12, 11.9), (10.8, 10.8)], "#003399")]


def _br():
    curve = []
    for i in range(9):
        t = i / 8.0
        x = 10.4 + 9.2 * t
        y = 11.6 - 3.6 * t - 1.6 * math.sin(math.pi * t)
        curve.append((x, y))
    return [R(0, 0, W, H, "#009C3B"),
            P([(15, 1.6), (28.2, 10), (15, 18.4), (1.8, 10)], "#FFDF00"),
            C(15, 10, 4.8, "#002776"), L(curve, 0.9, "#FFFFFF")]


def _cz():
    return hbands("#FFFFFF", "#D7141A")[:1] + [R(0, 10, W, 10, "#D7141A"),
                                              P([(0, 0), (15, 10), (0, H)], "#11457E")]


def _tr():
    return [R(0, 0, W, H, "#E30A17"), C(11.0, 10, 5.0, "#FFFFFF"), C(12.4, 10, 4.0, "#E30A17"),
            star(16.6, 10, 2.5, "#FFFFFF", rot=180)]


def _ct():
    f = [R(0, 0, W, H, "#FCDD09")]
    h = H / 9.0
    for i in (1, 3, 5, 7):
        f.append(R(0, i * h, W, h, "#DA121A"))
    return f


def _kr():
    red, blue = "#CD2E3A", "#0047A0"
    cx, cy, r = 15.0, 10.0, 5.0
    th = -33.7
    ux, uy = math.cos(math.radians(th)), math.sin(math.radians(th))
    f = [R(0, 0, W, H, "#FFFFFF"),
         A(cx, cy, r, 180 + th, 360 + th, red), A(cx, cy, r, th, 180 + th, blue),
         C(cx - ux * r / 2, cy - uy * r / 2, r / 2, blue),
         C(cx + ux * r / 2, cy + uy * r / 2, r / 2, red)]

    patterns = {(-1, -1): "SSS", (1, -1): "BSB", (-1, 1): "SBS", (1, 1): "BBB"}
    for (sx, sy), pat in patterns.items():
        px, py = cx + sx * 10.3, cy + sy * 6.6
        ang = math.degrees(math.atan2(cy - py, cx - px))
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        nx, ny = -dy, dx
        for i, ch in enumerate(pat):
            off = (i - 1) * 1.25
            bx, by = px + nx * off, py + ny * off
            if ch == "S":
                f.append(bar(bx, by, 4.4, 0.75, ang, "#000000"))
            else:
                for s in (-1.35, 1.35):
                    f.append(bar(bx + dx * s, by + dy * s, 1.7, 0.75, ang, "#000000"))
    return f


def _cn():
    yel = "#FFDE00"
    f = [R(0, 0, W, H, "#DE2910"), star(5.0, 5.0, 3.0, yel)]
    for sx, sy in ((10.0, 2.0), (12.0, 4.0), (12.0, 7.0), (10.0, 9.0)):
        rot = math.degrees(math.atan2(5.0 - sy, 5.0 - sx))
        f.append(star(sx, sy, 1.0, yel, rot=rot))
    return f


def _tw():
    cx, cy = 7.5, 5.0
    sun = star(cx, cy, 4.2, "#FFFFFF", n=12, ri=2.7)
    return [R(0, 0, W, H, "#FE0000"), R(0, 0, 15, 10, "#000095"), sun,
            C(cx, cy, 2.2, "#000095"), C(cx, cy, 1.75, "#FFFFFF")]


FLAGS = {
    "gb": _gb(),
    "ru": hbands("#FFFFFF", "#0039A6", "#D52B1E"),
    "ua": hbands("#0057B7", "#FFD700"),
    "bg": hbands("#FFFFFF", "#00966E", "#D62612"),
    "rs": _rs(),
    "de": hbands("#000000", "#DD0000", "#FFCE00"),
    "fr": vbands("#0055A4", "#FFFFFF", "#EF4135"),
    "es": _es(),
    "it": vbands("#009246", "#FFFFFF", "#CE2B37"),
    "pt": _pt(),
    "br": _br(),
    "nl": hbands("#AE1C28", "#FFFFFF", "#21468B"),
    "pl": hbands("#FFFFFF", "#DC143C"),
    "cz": _cz(),
    "se": [R(0, 0, W, H, "#006AA7"), R(8, 0, 4, H, "#FECC00"), R(0, 8, W, 4, "#FECC00")],
    "dk": [R(0, 0, W, H, "#C8102E"), R(9, 0, 3.4, H, "#FFFFFF"), R(0, 8.3, W, 3.4, "#FFFFFF")],
    "fi": [R(0, 0, W, H, "#FFFFFF"), R(8, 0, 4.2, H, "#003580"), R(0, 7.9, W, 4.2, "#003580")],
    "hu": hbands("#CD2A3E", "#FFFFFF", "#436F4D"),
    "tr": _tr(),
    "ct": _ct(),
    "jp": [R(0, 0, W, H, "#FFFFFF"), C(15, 10, 6, "#BC002D")],
    "kr": _kr(),
    "cn": _cn(),
    "tw": _tw(),
}


def _rgb(hexcol):
    h = hexcol.lstrip("#")
    return int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0


def _round_rect(cr, x, y, w, h, r):
    cr.new_path()
    cr.move_to(x + r, y)
    cr.line_to(x + w - r, y)
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.line_to(x + w, y + h - r)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.line_to(x + r, y + h)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.line_to(x, y + r)
    cr.arc(x + r, y + r, r, math.pi, math.pi * 1.5)
    cr.close_path()


def _poly(cr, pts):
    cr.new_path()
    cr.move_to(*pts[0])
    for p in pts[1:]:
        cr.line_to(*p)


def _paint(cr, p):
    kind = p[0]
    if kind == "R":
        cr.set_source_rgb(*_rgb(p[5]))
        cr.rectangle(p[1], p[2], p[3], p[4])
        cr.fill()
    elif kind == "P":
        cr.set_source_rgb(*_rgb(p[2]))
        _poly(cr, p[1])
        cr.close_path()
        cr.fill()
    elif kind == "C":
        cr.set_source_rgb(*_rgb(p[4]))
        cr.new_path()
        cr.arc(p[1], p[2], p[3], 0, 2 * math.pi)
        cr.fill()
    elif kind == "A":
        cr.set_source_rgb(*_rgb(p[6]))
        cr.new_path()
        cr.move_to(p[1], p[2])
        cr.arc(p[1], p[2], p[3], math.radians(p[4]), math.radians(p[5]))
        cr.close_path()
        cr.fill()
    elif kind == "L":
        cr.set_source_rgb(*_rgb(p[3]))
        _poly(cr, p[1])
        cr.set_line_width(p[2])
        cr.stroke()


def draw_flag(cr, code, width, height):
    """Draw the flag for language `code` into a width x height box (3:2 looks right)."""
    prims = FLAGS.get(FLAG_OF.get(code, code))
    if not prims:
        return
    cr.save()
    cr.scale(width / W, height / H)
    _round_rect(cr, 0, 0, W, H, 1.8)
    cr.clip()
    for p in prims:
        _paint(cr, p)
    cr.restore()
    cr.save()
    cr.scale(width / W, height / H)
    _round_rect(cr, 0.3, 0.3, W - 0.6, H - 0.6, 1.6)
    cr.set_source_rgba(0, 0, 0, 0.30)
    cr.set_line_width(0.6)
    cr.stroke()
    cr.restore()
