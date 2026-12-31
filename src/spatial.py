"""Cevap programı: yapısal ilişkilerden doğru yönü hesaplar.
Yapay zekâ kullanmaz, Türkçe veya İngilizce cümle okumaz."""

# (doğu-batı, kuzey-güney): doğu ve kuzey pozitif
MOVES = {
    "N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0),
    "NE": (1, 1), "NW": (-1, 1), "SE": (1, -1), "SW": (-1, -1),
}
LABELS = {
    "tr": {"N": "kuzey", "S": "güney", "E": "doğu", "W": "batı",
           "NE": "kuzeydoğu", "NW": "kuzeybatı", "SE": "güneydoğu", "SW": "güneybatı"},
    "en": {"N": "north", "S": "south", "E": "east", "W": "west",
           "NE": "northeast", "NW": "northwest", "SE": "southeast", "SW": "southwest"},
}


def positions(relations, start):
    """relations: [(a, yön, b)] = 'a, b'nin bir kare <yön>ündedir'.
    start'a bağlı olan herkesin konumunu bulur; bağlı olmayanlar sonuçta yer almaz."""
    pos = {start: (0, 0)}
    changed = True
    while changed:
        changed = False
        for a, d, b in relations:
            dx, dy = MOVES[d]
            for known, other, sign in ((b, a, 1), (a, b, -1)):
                if known in pos:
                    p = (pos[known][0] + sign * dx, pos[known][1] + sign * dy)
                    if other not in pos:
                        pos[other] = p
                        changed = True
                    elif pos[other] != p:
                        raise ValueError("çelişkili ilişkiler")
    return pos


def solve(relations, target, reference):
    """target, reference'a göre hangi yönde? Geçersiz durumda ValueError verir."""
    pos = positions(relations, reference)
    if target not in pos:
        raise ValueError("ilişkiler cevabı belirlemiyor")
    if len(set(pos.values())) != len(pos):
        raise ValueError("aynı karede iki kişi var")
    dx, dy = pos[target]
    if dx and dy and abs(dx) != abs(dy):
        raise ValueError("tam çapraz değil")
    sign = lambda v: (v > 0) - (v < 0)
    return next(k for k, v in MOVES.items() if v == (sign(dx), sign(dy)))
