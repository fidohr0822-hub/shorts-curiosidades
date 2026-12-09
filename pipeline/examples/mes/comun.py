# Ayudas para los lotes del mes (dic 2026 - ene 2027)
def e(em, label, bg, top=None, big=None, tag=None, rank=None):
    d = dict(type="emoji", emoji=em, label=label, bg=bg)
    if big: d.update(badge_top=top, badge_big=big)
    if tag: d["tag"] = tag
    if rank: d["rank"] = rank
    return d
def hero(em, bg, extras=()):
    return dict(type="hero", emojis=[em] if isinstance(em, str) else list(em), extras=list(extras), bg=bg)
def grid(ems, bg):
    return dict(type="emoji_grid", emojis=list(ems), bg=bg)
R, B, G, P, O, T = [170, 50, 40], [30, 80, 180], [40, 130, 70], [110, 50, 160], [190, 110, 30], [20, 120, 130]
TW = "Emojis: Twemoji (CC-BY 4.0)"
TAGS = "#datoscuriosos #sabiasque #curiosidades #shorts"
