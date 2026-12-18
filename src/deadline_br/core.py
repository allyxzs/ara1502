"""ARA 1502 — Deadline Calculator BR.

Business-day counting with a built-in Brazilian national-holiday table.
Educational planning aid: this does not replace a lawyer, public defender
or official court guidance; court recess and local rules can move a real
deadline.
"""
from datetime import date, timedelta

ACCENT = "#4ade80"
DISCLAIMER = ("Educational plain-language information only — this does not replace a lawyer, "
              "public defender, Procon or official court guidance, and is not legal advice "
              "for your specific case.")

FIXED = {(1, 1): "Confraternização Universal", (4, 21): "Tiradentes",
         (5, 1): "Dia do Trabalho", (9, 7): "Independência",
         (10, 12): "Nossa Senhora Aparecida", (11, 2): "Finados",
         (11, 15): "Proclamação da República", (11, 20): "Consciência Negra",
         (12, 25): "Natal"}


def easter(year):
    """Gregorian Computus."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1
    return date(year, month, day)


def holidays(year):
    """National holidays of `year`: {date: name} (fixed + movable)."""
    out = {date(year, m, d): name for (m, d), name in FIXED.items()}
    e = easter(year)
    out[e - timedelta(days=48)] = "Carnaval (segunda)"
    out[e - timedelta(days=47)] = "Carnaval (terça)"
    out[e - timedelta(days=2)] = "Sexta-feira Santa"
    out[e + timedelta(days=60)] = "Corpus Christi"
    return out


def _holiday_map(years, extra):
    m = {}
    for y in years:
        m.update(holidays(y))
    for iso in extra or []:
        m[date.fromisoformat(iso)] = "extra/local holiday (supplied)"
    return m


def is_business_day(d, hmap):
    return d.weekday() < 5 and d not in hmap


def add_business_days(start, n, extra_holidays=None):
    """Due date = n-th business day after `start` (start itself not counted)."""
    if n < 0:
        raise ValueError("business_days must be >= 0")
    hmap = _holiday_map(range(start.year - 1, start.year + 3), extra_holidays)
    skipped, counted, d = [], 0, start
    while counted < n:
        d += timedelta(days=1)
        if d.weekday() >= 5:
            skipped.append({"date": d.isoformat(), "reason": "weekend"})
        elif d in hmap:
            skipped.append({"date": d.isoformat(), "reason": "holiday: " + hmap[d]})
        else:
            counted += 1
    return {"agente": "ara1502", "start": start.isoformat(), "business_days": n,
            "due": d.isoformat(), "due_weekday": d.strftime("%A"),
            "calendar_days": (d - start).days, "skipped": skipped,
            "disclaimer": DISCLAIMER}


def count_business_days(start, end, extra_holidays=None):
    """Business days in (start, end]."""
    if end < start:
        raise ValueError("end must be >= start")
    hmap = _holiday_map(range(start.year - 1, end.year + 2), extra_holidays)
    days, d = [], start
    while d < end:
        d += timedelta(days=1)
        if is_business_day(d, hmap):
            days.append(d.isoformat())
    return {"agente": "ara1502", "start": start.isoformat(), "end": end.isoformat(),
            "business_days": len(days), "days": days, "disclaimer": DISCLAIMER}


def analyze(data):
    if not isinstance(data, dict) or "start" not in data:
        raise ValueError('provide {"start":"YYYY-MM-DD","business_days":N} or {"start":...,"end":...}')
    start = date.fromisoformat(str(data["start"]))
    extra = data.get("extra_holidays") or []
    if "end" in data:
        return count_business_days(start, date.fromisoformat(str(data["end"])), extra)
    return add_business_days(start, int(data.get("business_days", 0)), extra)


DEMO = {"start": "2026-12-18", "business_days": 15, "extra_holidays": ["2026-12-24"]}


def demo_result():
    return analyze(DEMO)


TITLES = {"en": "ARA 1502 — Deadline Calculator BR (demo, 2026-12-18)",
          "pt": "ARA 1502 — Calculadora de Prazos BR (demo, 2026-12-18)",
          "es": "ARA 1502 — Calculadora de Plazos BR (demo, 2026-12-18)"}
LABELS = {"en": ("start", "business days", "due", "skipped"),
          "pt": ("início", "dias úteis", "vence", "pulados"),
          "es": ("inicio", "días hábiles", "vence", "saltados")}


def result_text(r, lang="en"):
    s, bd, due, sk = LABELS.get(lang, LABELS["en"])
    lines = [TITLES.get(lang, TITLES["en"])]
    if "due" in r:
        lines.append(f"- {s} {r['start']} + {r['business_days']} {bd} -> {due} {r['due']} ({r['due_weekday']}, {r['calendar_days']} calendar days)")
        lines.append(f"- {sk}: " + "; ".join(f"{x['date']} {x['reason']}" for x in r["skipped"]))
    else:
        lines.append(f"- {s} {r['start']} -> {r['end']}: {r['business_days']} {bd}")
    lines.append("! " + DISCLAIMER)
    return "\n".join(lines) + "\n"


def chart_svg():
    """Business days per month, Jan–Jun 2027 (deterministic)."""
    rows = []
    for month in range(1, 7):
        first = date(2027, month, 1)
        nxt = date(2027, month + 1, 1) if month < 12 else date(2028, 1, 1)
        r = count_business_days(first - timedelta(days=1), nxt - timedelta(days=1))
        rows.append((first.strftime("%Y-%m"), r["business_days"]))
    mx = max(v for _, v in rows)
    h = 90 + len(rows) * 54
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="sans-serif">',
             f'<rect width="760" height="{h}" rx="18" fill="#0b0f1a"/>',
             '<text x="34" y="44" font-size="22" font-weight="bold" fill="#f4f6fb">ARA 1502 — business days per month (2027)</text>']
    for i, (label, v) in enumerate(rows):
        y = 74 + i * 54
        w = max(4, int(430 * v / mx))
        parts.append(f'<text x="34" y="{y+20}" font-size="15" fill="#cbd5e1">{label}</text>')
        parts.append(f'<rect x="250" y="{y}" width="{w}" height="26" rx="8" fill="{ACCENT}"/>')
        parts.append(f'<text x="{262+w}" y="{y+19}" font-size="15" font-weight="bold" fill="#f4f6fb">{v}.0 days</text>')
    parts.append("</svg>\n")
    return "".join(parts)
