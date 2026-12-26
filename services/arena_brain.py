"""GraftArena brain — a plain Python module with public methods.

Hosted through Graftcode Gateway (`gg --modules ./services`) every public
method below becomes callable from Node.js / .NET / Java / Go as a strongly
typed Graft, with no REST routes, DTOs or SDK code written by us.
Docs: https://docs.graftcode.com/quick-start/expose-backend/python

The battle engine is deterministic integer math, mirrored 1:1 in
web/engine.js so the browser demo and this service agree on every seed
(proven by tests/test_parity.py).
"""

GRAFTS = {
    # id: (language, atk, def, spd, hp)
    "py-brain": ("Python", 14, 4, 6, 20),
    "node-reflex": ("Node.js", 10, 3, 14, 10),
    "go-shield": ("Go", 7, 14, 5, 35),
    "java-forge": ("Java", 12, 9, 7, 25),
    "dotnet-core": (".NET", 11, 10, 8, 28),
    "cpp-blade": ("C++", 17, 2, 10, 8),
    "ruby-charm": ("Ruby", 9, 6, 11, 18),
    "php-potion": ("PHP", 8, 7, 9, 30),
}


class ArenaBrain:
    """Public surface exposed by Graftcode Gateway."""

    @staticmethod
    def catalog() -> list:
        return [
            {"id": gid, "language": lang, "atk": atk, "def": dfn, "spd": spd, "hp": hp}
            for gid, (lang, atk, dfn, spd, hp) in sorted(GRAFTS.items())
        ]

    @staticmethod
    def bot_stats(loadout: list) -> dict:
        atk = dfn = spd = 0
        hp = 100
        langs = []
        for gid in loadout:
            lang, a, d, s, h = GRAFTS[gid]
            atk += a; dfn += d; spd += s; hp += h
            if lang not in langs:
                langs.append(lang)
        # Polyglot bonus: every extra language grafted adds +2 atk.
        atk += 2 * max(0, len(langs) - 1)
        return {"atk": atk, "def": dfn, "spd": spd, "hp": hp, "languages": langs}

    @staticmethod
    def battle(seed: int, loadout_a: list, loadout_b: list) -> dict:
        a = ArenaBrain.bot_stats(loadout_a)
        b = ArenaBrain.bot_stats(loadout_b)
        hp_a, hp_b = a["hp"], b["hp"]
        state = seed % 2147483648 or 1
        log = []

        def roll(n):
            nonlocal state
            state = (state * 1103515245 + 12345) % 2147483648
            return state % n

        first = "A" if a["spd"] >= b["spd"] else "B"
        rnd = 0
        while hp_a > 0 and hp_b > 0 and rnd < 60:
            rnd += 1
            for turn in ([first, "B" if first == "A" else "A"]):
                if hp_a <= 0 or hp_b <= 0:
                    break
                if turn == "A":
                    dmg = max(1, a["atk"] - b["def"] // 2 + roll(9) - 4)
                    crit = roll(100) < 12
                    if crit:
                        dmg *= 2
                    hp_b -= dmg
                    log.append(f"R{rnd} A hits B for {dmg}{' CRIT' if crit else ''} (B hp {max(0, hp_b)})")
                else:
                    dmg = max(1, b["atk"] - a["def"] // 2 + roll(9) - 4)
                    crit = roll(100) < 12
                    if crit:
                        dmg *= 2
                    hp_a -= dmg
                    log.append(f"R{rnd} B hits A for {dmg}{' CRIT' if crit else ''} (A hp {max(0, hp_a)})")
        winner = "A" if hp_b <= 0 else "B" if hp_a <= 0 else ("A" if hp_a >= hp_b else "B")
        return {"winner": winner, "rounds": rnd, "hp_a": max(0, hp_a),
                "hp_b": max(0, hp_b), "log": log}
