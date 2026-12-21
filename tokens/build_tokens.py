#!/usr/bin/env python3
"""
Admin Pro Plus Design System — token generator (v1.0.0)
مصدر واحد لكل الـ tokens: يولّد tokens.json و tokens.css و tailwind.config.js و flutter_theme.dart
التشغيل:  python3 build_tokens.py
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = "1.0.0"

# ───────────────────────── 1. Brand colors (sampled from the 2025 logo files) ─────────────────────────
BRAND = {
    "blue":   "#2294D2",   # الأساسي — الاستشارات / الإجراءات
    "orange": "#F4891F",   # التدريب / الدورات
    "green":  "#52AA47",   # الإنجاز / الشهادات
    "red":    "#EB253D",   # المؤتمرات / التنبيهات
}
NAVY_ANCHOR = "#0B2A4A"    # أزرق ليلي للواجهات التسويقية (الاتجاه الهجين)

# ───────────────────────── OKLab helpers ─────────────────────────
def hex2rgb(h): h = h.lstrip("#"); return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
def rgb2hex(c): return "#" + "".join(f"{round(max(0,min(1,v))*255):02X}" for v in c)
def to_lin(v): return v/12.92 if v <= 0.04045 else ((v+0.055)/1.055) ** 2.4
def to_srgb(v): return 12.92*v if v <= 0.0031308 else 1.055*(v ** (1/2.4)) - 0.055

def rgb2oklch(h):
    r, g, b = [to_lin(v) for v in hex2rgb(h)]
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = [math.copysign(abs(x) ** (1/3), x) for x in (l, m, s)]
    L = 0.2104542553*l + 0.7936177850*m - 0.0040720468*s
    A = 1.9779984951*l - 2.4285922050*m + 0.4505937099*s
    B = 0.0259040371*l + 0.7827717662*m - 0.8086757660*s
    return L, math.hypot(A, B), math.atan2(B, A)

def oklch2rgb(L, C, H):
    A, B = C*math.cos(H), C*math.sin(H)
    l = (L + 0.3963377774*A + 0.2158037573*B) ** 3
    m = (L - 0.1055613458*A - 0.0638541728*B) ** 3
    s = (L - 0.0894841775*A - 1.2914855480*B) ** 3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s
    g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s
    b = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    return [r, g, b]

def in_gamut(rgb): return all(-1e-4 <= v <= 1+1e-4 for v in rgb)

def oklch_hex(L, C, H):
    while C > 0 and not in_gamut(oklch2rgb(L, C, H)):
        C -= 0.002
    return rgb2hex([to_srgb(max(0, min(1, v))) for v in oklch2rgb(L, C, H)])

def luminance(h):
    r, g, b = [to_lin(v) for v in hex2rgb(h)]
    return 0.2126*r + 0.7152*g + 0.0722*b

def contrast(a, b):
    la, lb = sorted([luminance(a), luminance(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

# ───────────────────────── 2. Scales ─────────────────────────
STEPS   = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
L_LAD   = {50:.975, 100:.945, 200:.89, 300:.82, 400:.745, 600:.535, 700:.455, 800:.375, 900:.295, 950:.225}
C_LAD   = {50:.14, 100:.28, 200:.5, 300:.74, 400:.92, 500:1, 600:.95, 700:.86, 800:.76, 900:.64, 950:.52}

def scale(base, lock_500=True):
    L0, C0, H = rgb2oklch(base)
    out = {}
    for s in STEPS:
        if s == 500 and lock_500:
            out[s] = base.upper(); continue
        out[s] = oklch_hex(L_LAD.get(s, L0), C0 * C_LAD[s], H)
    return out

def navy_scale():
    _, C0, H = rgb2oklch(NAVY_ANCHOR)
    lad = {50:.975,100:.94,200:.87,300:.77,400:.64,500:.52,600:.43,700:.36,800:.31,900:.27,950:.2}
    cl  = {50:.35,100:.45,200:.6,300:.75,400:.9,500:1,600:1,700:1,800:1,900:1,950:.9}
    out = {s: oklch_hex(lad[s], C0*cl[s]*1.35 if s < 900 else C0*cl[s], H) for s in STEPS}
    out[900] = NAVY_ANCHOR
    return out

def neutral_scale():
    _, _, H = rgb2oklch(BRAND["blue"])
    lad = {50:.985,100:.965,200:.925,300:.87,400:.72,500:.58,600:.48,700:.40,800:.31,900:.23,950:.165}
    ch  = {50:.003,100:.005,200:.008,300:.011,400:.015,500:.018,600:.02,700:.022,800:.024,900:.026,950:.024}
    return {s: oklch_hex(lad[s], ch[s], H) for s in STEPS}

PRIMS = {k: scale(v) for k, v in BRAND.items()}
PRIMS["navy"] = navy_scale()
PRIMS["neutral"] = neutral_scale()
PRIMS["white"] = "#FFFFFF"
PRIMS["black"] = "#000000"

def P(ref):  # "blue.600" -> hex
    if ref in ("white", "black"): return PRIMS[ref]
    n, s = ref.split("."); return PRIMS[n][int(s)]

# ───────────────────────── 3. Semantic tokens (light + 3 dark options) ─────────────────────────
# كل قيمة مرجع لـ primitive.  name -> ref
SEMANTIC = {
  "light": {
    "bg-canvas": "neutral.50", "bg-surface": "white", "bg-surface-raised": "white", "bg-subtle": "neutral.100",
    "bg-muted": "neutral.200", "bg-inverse": "navy.900", "bg-brand": "navy.900", "bg-brand-soft": "blue.50",
    "text-primary": "neutral.900", "text-secondary": "neutral.700", "text-muted": "neutral.600",
    "text-inverse": "white", "text-on-action": "white", "text-link": "blue.600", "text-brand": "blue.700",
    "border-subtle": "neutral.200", "border-default": "neutral.300", "border-strong": "neutral.500", "border-focus": "blue.500",
    "action-primary": "blue.600", "action-primary-hover": "blue.700", "action-primary-active": "blue.800",
    "action-secondary": "navy.900", "action-secondary-hover": "navy.800", "text-on-secondary": "white",
    "action-ghost-hover": "blue.50", "action-disabled": "neutral.200", "text-disabled": "neutral.400",
    "success-fg": "green.700", "success-bg": "green.50", "success-border": "green.300", "success-solid": "green.600",
    "warning-fg": "orange.700", "warning-bg": "orange.50", "warning-border": "orange.300", "warning-solid": "orange.500",
    "danger-fg": "red.600", "danger-bg": "red.50", "danger-border": "red.300", "danger-solid": "red.600",
    "info-fg": "blue.700", "info-bg": "blue.50", "info-border": "blue.300", "info-solid": "blue.600",
    "cat-training": "orange.500", "cat-training-fg": "orange.700", "cat-training-bg": "orange.50",
    "cat-certificate": "green.500", "cat-certificate-fg": "green.700", "cat-certificate-bg": "green.50",
    "cat-event": "red.500", "cat-event-fg": "red.600", "cat-event-bg": "red.50",
    "cat-consulting": "blue.500", "cat-consulting-fg": "blue.700", "cat-consulting-bg": "blue.50",
  },
  "dark-navy": {
    "bg-canvas": "navy.950", "bg-surface": "navy.900", "bg-surface-raised": "navy.800", "bg-subtle": "navy.800",
    "bg-muted": "navy.700", "bg-inverse": "neutral.50", "bg-brand": "navy.950", "bg-brand-soft": "navy.800",
    "text-primary": "neutral.50", "text-secondary": "navy.200", "text-muted": "navy.300",
    "text-inverse": "navy.950", "text-on-action": "navy.950", "text-link": "blue.300", "text-brand": "blue.300",
    "border-subtle": "navy.800", "border-default": "navy.700", "border-strong": "navy.400", "border-focus": "blue.400",
    "action-primary": "blue.400", "action-primary-hover": "blue.300", "action-primary-active": "blue.200",
    "action-secondary": "neutral.50", "action-secondary-hover": "neutral.200", "text-on-secondary": "navy.950",
    "action-ghost-hover": "navy.800", "action-disabled": "navy.800", "text-disabled": "navy.400",
    "success-fg": "green.300", "success-bg": "green.950", "success-border": "green.800", "success-solid": "green.400",
    "warning-fg": "orange.300", "warning-bg": "orange.950", "warning-border": "orange.800", "warning-solid": "orange.400",
    "danger-fg": "red.300", "danger-bg": "red.950", "danger-border": "red.800", "danger-solid": "red.400",
    "info-fg": "blue.300", "info-bg": "blue.950", "info-border": "blue.800", "info-solid": "blue.400",
    "cat-training": "orange.400", "cat-training-fg": "orange.300", "cat-training-bg": "orange.950",
    "cat-certificate": "green.400", "cat-certificate-fg": "green.300", "cat-certificate-bg": "green.950",
    "cat-event": "red.400", "cat-event-fg": "red.300", "cat-event-bg": "red.950",
    "cat-consulting": "blue.400", "cat-consulting-fg": "blue.300", "cat-consulting-bg": "blue.950",
  },
}
# Graphite: محايد رمادي دافئ النبرة — نفس المنطق مع neutral بدل navy
_g = dict(SEMANTIC["dark-navy"])
_g.update({
    "bg-canvas": "neutral.950", "bg-surface": "neutral.900", "bg-surface-raised": "neutral.800", "bg-subtle": "neutral.800",
    "bg-muted": "neutral.700", "bg-brand": "navy.950", "bg-brand-soft": "neutral.800",
    "text-secondary": "neutral.300", "text-muted": "neutral.400", "text-inverse": "neutral.950", "text-on-action": "neutral.950",
    "border-subtle": "neutral.800", "border-default": "neutral.700", "border-strong": "neutral.500",
    "action-ghost-hover": "neutral.800", "action-disabled": "neutral.800", "text-disabled": "neutral.500",
    "text-on-secondary": "neutral.950",
})
SEMANTIC["dark-graphite"] = _g
# Midnight: أسود حقيقي لشاشات OLED وأعلى تباين
_m = dict(_g)
_m.update({
    "bg-canvas": "black", "bg-surface": "neutral.950", "bg-surface-raised": "neutral.900", "bg-subtle": "neutral.900",
    "bg-muted": "neutral.800", "bg-brand": "black",
    "text-primary": "white", "text-secondary": "neutral.200", "text-muted": "neutral.300",
    "border-subtle": "neutral.800", "border-default": "neutral.600", "border-strong": "neutral.400",
    "action-primary": "blue.300", "action-primary-hover": "blue.200", "action-primary-active": "blue.100",
    "text-link": "blue.200", "text-brand": "blue.200", "border-focus": "blue.300",
    "action-ghost-hover": "neutral.900", "action-disabled": "neutral.900", "text-on-action": "black",
})
SEMANTIC["dark-midnight"] = _m

# ───────────────────────── 4. Non-color tokens ─────────────────────────
FONT_STACK = '"Hacen Saudi Arabia", "Segoe UI", Tahoma, "Geeza Pro", "Arial", sans-serif'
TYPE = {  # name: [size px, line-height, weight, usage]
    "display-1": [56, 1.25, 800, "عناوين الواجهات التسويقية الكبرى"],
    "display-2": [44, 1.3, 800, "عنوان قسم رئيسي"],
    "h1": [36, 1.35, 800, "عنوان الصفحة"],
    "h2": [28, 1.4, 800, "عنوان قسم"],
    "h3": [22, 1.45, 800, "عنوان بطاقة / مجموعة"],
    "h4": [18, 1.5, 800, "عنوان فرعي"],
    "body-lg": [18, 1.8, 400, "فقرات المقدمة ووصف الدورة"],
    "body": [16, 1.75, 400, "النص الأساسي"],
    "body-sm": [14, 1.7, 400, "نصوص الواجهة الثانوية"],
    "label": [14, 1.4, 800, "تسميات الحقول والأزرار"],
    "caption": [12, 1.6, 400, "ملاحظات، تواريخ، بيانات وصفية"],
}
SPACE = {"0": 0, "0.5": 2, "1": 4, "2": 8, "3": 12, "4": 16, "5": 20, "6": 24, "8": 32, "10": 40, "12": 48, "16": 64, "20": 80, "24": 96, "32": 128}
RADIUS = {"none": 0, "xs": 4, "sm": 8, "md": 12, "lg": 16, "xl": 24, "2xl": 32, "full": 9999}
LEAF = {  # border-radius shorthand  "TL&BR  TR&BL" — مستوحى من بتلات الشعار
    "leaf-sm": "4px 12px", "leaf-md": "4px 20px", "leaf-lg": "6px 32px", "leaf-xl": "8px 48px",
}
SHADOW = {
    "xs": "0 1px 2px rgba(11,42,74,.06)",
    "sm": "0 1px 3px rgba(11,42,74,.08), 0 1px 2px rgba(11,42,74,.04)",
    "md": "0 4px 12px -2px rgba(11,42,74,.10), 0 2px 4px -2px rgba(11,42,74,.06)",
    "lg": "0 12px 28px -6px rgba(11,42,74,.14), 0 4px 8px -4px rgba(11,42,74,.06)",
    "xl": "0 24px 48px -12px rgba(11,42,74,.22)",
}
SHADOW_DARK = {
    "xs": "0 1px 2px rgba(0,0,0,.4)", "sm": "0 1px 3px rgba(0,0,0,.45)",
    "md": "0 4px 12px -2px rgba(0,0,0,.5)", "lg": "0 12px 28px -6px rgba(0,0,0,.55)", "xl": "0 24px 48px -12px rgba(0,0,0,.65)",
}
MOTION = {
    "duration": {"instant": "80ms", "fast": "140ms", "base": "220ms", "slow": "340ms", "slower": "520ms"},
    "easing": {"standard": "cubic-bezier(.2,0,0,1)", "emphasized": "cubic-bezier(.3,0,0,1.1)", "exit": "cubic-bezier(.4,0,1,1)"},
}
BREAKPOINTS = {"sm": 640, "md": 768, "lg": 1024, "xl": 1280, "2xl": 1536}
Z = {"base": 0, "dropdown": 1000, "sticky": 1100, "overlay": 1200, "modal": 1300, "toast": 1400, "tooltip": 1500}

# ───────────────────────── 5. Contrast audit ─────────────────────────
PAIRS = [  # fg, bg, kind(text|large|ui)
    ("text-primary", "bg-surface", "text"), ("text-secondary", "bg-surface", "text"), ("text-muted", "bg-surface", "text"),
    ("text-primary", "bg-canvas", "text"), ("text-secondary", "bg-canvas", "text"),
    ("text-link", "bg-surface", "text"), ("text-brand", "bg-brand-soft", "text"),
    ("text-on-action", "action-primary", "text"), ("text-on-action", "action-primary-hover", "text"),
    ("text-on-secondary", "action-secondary", "text"), ("text-inverse", "bg-inverse", "text"),
    ("success-fg", "success-bg", "text"), ("warning-fg", "warning-bg", "text"),
    ("danger-fg", "danger-bg", "text"), ("info-fg", "info-bg", "text"),
    ("cat-training-fg", "cat-training-bg", "text"), ("cat-certificate-fg", "cat-certificate-bg", "text"),
    ("cat-event-fg", "cat-event-bg", "text"), ("cat-consulting-fg", "cat-consulting-bg", "text"),
    ("border-strong", "bg-surface", "ui"), ("border-focus", "bg-surface", "ui"), ("action-primary", "bg-surface", "ui"),
]

def audit():
    res = {}
    for theme, sem in SEMANTIC.items():
        rows = []
        for fg, bg, kind in PAIRS:
            r = contrast(P(sem[fg]), P(sem[bg]))
            need_aa = 4.5 if kind == "text" else 3.0
            need_aaa = 7.0 if kind == "text" else 4.5
            rows.append({"fg": fg, "bg": bg, "kind": kind, "ratio": round(r, 2), "AA": r >= need_aa, "AAA": r >= need_aaa})
        res[theme] = rows
    return res

# ───────────────────────── 6. Writers ─────────────────────────
def write_json(aud):
    data = {
        "$schema": "admin-pro-plus-design-tokens", "version": VERSION,
        "brand": BRAND, "primitives": {k: ({str(s): v for s, v in PRIMS[k].items()} if isinstance(PRIMS[k], dict) else PRIMS[k]) for k in PRIMS},
        "semantic": {t: {k: {"ref": v, "value": P(v)} for k, v in sem.items()} for t, sem in SEMANTIC.items()},
        "typography": {"fontFamily": FONT_STACK, "weights": {"regular": 400, "heavy": 800},
                       "scale": {k: {"size": v[0], "lineHeight": v[1], "weight": v[2], "usage": v[3]} for k, v in TYPE.items()}},
        "space": SPACE, "radius": RADIUS, "leaf": LEAF, "shadow": SHADOW, "shadowDark": SHADOW_DARK,
        "motion": MOTION, "breakpoints": BREAKPOINTS, "zIndex": Z, "contrastAudit": aud,
    }
    with open(os.path.join(HERE, "tokens.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    # نسخة JS تقرؤها صفحة التوثيق (تعمل حتى عند فتح الملف محلياً)
    with open(os.path.join(HERE, "tokens.js"), "w", encoding="utf-8") as f:
        f.write("window.AP_TOKENS = " + json.dumps(data, ensure_ascii=False) + ";\n")

def write_css():
    L = [f"/* Admin Pro Plus Design System — tokens v{VERSION}\n   مولّد تلقائياً من build_tokens.py — لا تعدّل يدوياً */\n",
         '@font-face{font-family:"Hacen Saudi Arabia";src:url("../assets/fonts/HacenSaudiArabia.ttf") format("truetype");font-weight:100 599;font-style:normal;font-display:swap}',
         '@font-face{font-family:"Hacen Saudi Arabia";src:url("../assets/fonts/HacenSaudiArabia-XL.ttf") format("truetype");font-weight:600 900;font-style:normal;font-display:swap}\n',
         ":root{"]
    L.append("  /* primitives */")
    for n, sc in PRIMS.items():
        if isinstance(sc, dict):
            for s, v in sc.items(): L.append(f"  --{n}-{s}: {v};")
        else: L.append(f"  --{n}: {sc};")
    L.append(f"  --font-sans: {FONT_STACK};\n  --fw-regular: 400;\n  --fw-heavy: 800;")
    for k, v in TYPE.items():
        L.append(f"  --fs-{k}: {v[0]/16:.4g}rem; --lh-{k}: {v[1]}; --fw-{k}: {v[2]};")
    for k, v in SPACE.items(): L.append(f"  --space-{k.replace('.', '_')}: {v/16:.4g}rem;")
    for k, v in RADIUS.items(): L.append(f"  --radius-{k}: {v}px;")
    for k, v in LEAF.items(): L.append(f"  --radius-{k}: {v};")
    for k, v in MOTION["duration"].items(): L.append(f"  --duration-{k}: {v};")
    for k, v in MOTION["easing"].items(): L.append(f"  --ease-{k}: {v};")
    for k, v in Z.items(): L.append(f"  --z-{k}: {v};")
    L.append("  --container-max: 1280px;\n  --focus-ring: 0 0 0 3px var(--bg-surface), 0 0 0 5px var(--border-focus);")
    L.append("}\n")
    sel = {"light": ':root, [data-theme="light"]', "dark-navy": '[data-theme="dark-navy"]',
           "dark-graphite": '[data-theme="dark-graphite"]', "dark-midnight": '[data-theme="dark-midnight"]'}
    for t, sem in SEMANTIC.items():
        L.append(sel[t] + "{")
        L.append(f"  color-scheme: {'light' if t == 'light' else 'dark'};")
        for k, v in sem.items():
            ref = v if v in ("white", "black") else v.replace(".", "-")
            L.append(f"  --{k}: var(--{ref});")
        for k, v in (SHADOW if t == "light" else SHADOW_DARK).items(): L.append(f"  --shadow-{k}: {v};")
        L.append("}\n")
    L.append("@media (prefers-reduced-motion: reduce){:root{--duration-fast:0ms;--duration-base:0ms;--duration-slow:0ms;--duration-slower:0ms}}")
    with open(os.path.join(HERE, "tokens.css"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")

def write_tailwind():
    sem_keys = list(SEMANTIC["light"].keys())
    colors = {n: ({str(s): f"var(--{n}-{s})" for s in sc} if isinstance(sc, dict) else f"var(--{n})") for n, sc in PRIMS.items()}
    colors.update({k: f"var(--{k})" for k in sem_keys})
    cfg = {
        "darkMode": ["selector", '[data-theme^="dark"]'],
        "theme": {"extend": {
            "colors": colors,
            "fontFamily": {"sans": ["Hacen Saudi Arabia", "Segoe UI", "Tahoma", "Geeza Pro", "Arial", "sans-serif"]},
            "fontSize": {k: [f"{v[0]/16:.4g}rem", {"lineHeight": str(v[1]), "fontWeight": str(v[2])}] for k, v in TYPE.items()},
            "spacing": {k: f"{v/16:.4g}rem" for k, v in SPACE.items()},
            "borderRadius": {**{k: f"{v}px" for k, v in RADIUS.items()}, **LEAF},
            "boxShadow": {k: f"var(--shadow-{k})" for k in SHADOW},
            "screens": {k: f"{v}px" for k, v in BREAKPOINTS.items()},
            "transitionDuration": {k: v for k, v in MOTION["duration"].items()},
            "transitionTimingFunction": MOTION["easing"],
            "zIndex": {k: str(v) for k, v in Z.items()},
        }},
    }
    js = (f"// Admin Pro Plus — Tailwind theme v{VERSION} (generated)\n"
          "// يتطلب استيراد tokens.css في الملف الرئيسي للتطبيق\n"
          "/** @type {import('tailwindcss').Config} */\nmodule.exports = " + json.dumps(cfg, ensure_ascii=False, indent=2) + ";\n")
    with open(os.path.join(HERE, "tailwind.config.js"), "w", encoding="utf-8") as f:
        f.write(js)

def write_flutter():
    def c(h): return f"Color(0xFF{h.lstrip('#')})"
    lt, dk = SEMANTIC["light"], SEMANTIC["dark-navy"]
    def scheme(sem, bright):
        return f"""ColorScheme(
    brightness: Brightness.{bright},
    primary: {c(P(sem['action-primary']))},
    onPrimary: {c(P(sem['text-on-action']))},
    secondary: {c(P(sem['action-secondary']))},
    onSecondary: {c(P(sem['text-on-secondary']))},
    tertiary: {c(P(sem['cat-training']))},
    error: {c(P(sem['danger-solid']))},
    onError: {c(P('white'))},
    surface: {c(P(sem['bg-surface']))},
    onSurface: {c(P(sem['text-primary']))},
    onSurfaceVariant: {c(P(sem['text-secondary']))},
    outline: {c(P(sem['border-default']))},
    outlineVariant: {c(P(sem['border-subtle']))},
  )"""
    tt = "\n".join(f"    {n}: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: {TYPE[k][0]}, height: {TYPE[k][1]}, fontWeight: FontWeight.w{TYPE[k][2]})," for n, k in
                   [("displayLarge", "display-1"), ("displayMedium", "display-2"), ("headlineLarge", "h1"), ("headlineMedium", "h2"),
                    ("titleLarge", "h3"), ("titleMedium", "h4"), ("bodyLarge", "body-lg"), ("bodyMedium", "body"),
                    ("bodySmall", "body-sm"), ("labelLarge", "label"), ("labelSmall", "caption")])
    dart = f"""// Admin Pro Plus — Flutter theme v{VERSION} (generated)
// pubspec.yaml → fonts: family HacenSaudiArabia: HacenSaudiArabia.ttf (400) + HacenSaudiArabia-XL.ttf (weight: 800)
import 'package:flutter/material.dart';

class AppColors {{
{chr(10).join(f"  static const {n}{s} = {c(v)};" for n, sc in PRIMS.items() if isinstance(sc, dict) for s, v in sc.items())}
}}

const _textTheme = TextTheme(
{tt}
);

final ThemeData appLightTheme = ThemeData(
  useMaterial3: true,
  fontFamily: 'HacenSaudiArabia',
  colorScheme: {scheme(lt, 'light')},
  scaffoldBackgroundColor: {c(P(lt['bg-canvas']))},
  textTheme: _textTheme,
);

final ThemeData appDarkTheme = ThemeData(
  useMaterial3: true,
  fontFamily: 'HacenSaudiArabia',
  colorScheme: {scheme(dk, 'dark')},
  scaffoldBackgroundColor: {c(P(dk['bg-canvas']))},
  textTheme: _textTheme,
);
"""
    with open(os.path.join(HERE, "flutter_theme.dart"), "w", encoding="utf-8") as f:
        f.write(dart)

if __name__ == "__main__":
    aud = audit()
    write_json(aud); write_css(); write_tailwind(); write_flutter()
    for t, rows in aud.items():
        fails = [r for r in rows if not r["AA"]]
        print(f"{t:14s} AA pass {len(rows)-len(fails)}/{len(rows)}", *(f"\n   FAIL {r['fg']} on {r['bg']}: {r['ratio']}" for r in fails))
    for n in ("blue", "orange", "green", "red", "navy", "neutral"):
        print(n.ljust(8), " ".join(PRIMS[n][s] for s in STEPS))
    print("brand on white:", {k: round(contrast(v, '#FFFFFF'), 2) for k, v in BRAND.items()})
