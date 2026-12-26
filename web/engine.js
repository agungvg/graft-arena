// GraftArena engine — 1:1 mirror of services/arena_brain.py (the Python
// module hosted via Graftcode Gateway). Deterministic integer math; parity
// with Python is proven by tests/test_parity.py on every seed in the suite.
export const GRAFTS = {
  "py-brain":    { language: "Python",  atk: 14, def: 4,  spd: 6,  hp: 20, name: "PyBrain",    verb: "predicts" },
  "node-reflex": { language: "Node.js", atk: 10, def: 3,  spd: 14, hp: 10, name: "NodeReflex", verb: "dashes" },
  "go-shield":   { language: "Go",      atk: 7,  def: 14, spd: 5,  hp: 35, name: "GoShield",   verb: "blocks" },
  "java-forge":  { language: "Java",    atk: 12, def: 9,  spd: 7,  hp: 25, name: "JavaForge",  verb: "hammers" },
  "dotnet-core": { language: ".NET",    atk: 11, def: 10, spd: 8,  hp: 28, name: "DotNetCore", verb: "compiles" },
  "cpp-blade":   { language: "C++",     atk: 17, def: 2,  spd: 10, hp: 8,  name: "CppBlade",   verb: "slashes" },
  "ruby-charm":  { language: "Ruby",    atk: 9,  def: 6,  spd: 11, hp: 18, name: "RubyCharm",  verb: "charms" },
  "php-potion":  { language: "PHP",     atk: 8,  def: 7,  spd: 9,  hp: 30, name: "PhpPotion",  verb: "heals" },
};

export function botStats(loadout) {
  let atk = 0, def = 0, spd = 0, hp = 100;
  const languages = [];
  for (const id of loadout) {
    const g = GRAFTS[id];
    atk += g.atk; def += g.def; spd += g.spd; hp += g.hp;
    if (!languages.includes(g.language)) languages.push(g.language);
  }
  atk += 2 * Math.max(0, languages.length - 1); // polyglot bonus
  return { atk, def, spd, hp, languages };
}

export function battle(seed, loadoutA, loadoutB) {
  const a = botStats(loadoutA), b = botStats(loadoutB);
  let hpA = a.hp, hpB = b.hp;
  let state = (seed % 2147483648) || 1;
  const roll = (n) => {
    state = Number((BigInt(state) * 1103515245n + 12345n) % 2147483648n);
    return state % n;
  };
  const log = [];
  const first = a.spd >= b.spd ? "A" : "B";
  let rnd = 0;
  while (hpA > 0 && hpB > 0 && rnd < 60) {
    rnd++;
    for (const turn of [first, first === "A" ? "B" : "A"]) {
      if (hpA <= 0 || hpB <= 0) break;
      if (turn === "A") {
        let dmg = Math.max(1, a.atk - Math.floor(b.def / 2) + roll(9) - 4);
        const crit = roll(100) < 12;
        if (crit) dmg *= 2;
        hpB -= dmg;
        log.push({ round: rnd, side: "A", dmg, crit, hpA: Math.max(0, hpA), hpB: Math.max(0, hpB),
                   text: `R${rnd} A hits B for ${dmg}${crit ? " CRIT" : ""} (B hp ${Math.max(0, hpB)})` });
      } else {
        let dmg = Math.max(1, b.atk - Math.floor(a.def / 2) + roll(9) - 4);
        const crit = roll(100) < 12;
        if (crit) dmg *= 2;
        hpA -= dmg;
        log.push({ round: rnd, side: "B", dmg, crit, hpA: Math.max(0, hpA), hpB: Math.max(0, hpB),
                   text: `R${rnd} B hits A for ${dmg}${crit ? " CRIT" : ""} (A hp ${Math.max(0, hpA)})` });
      }
    }
  }
  const winner = hpB <= 0 ? "A" : hpA <= 0 ? "B" : (hpA >= hpB ? "A" : "B");
  return { winner, rounds: rnd, hpA: Math.max(0, hpA), hpB: Math.max(0, hpB), log, statsA: a, statsB: b };
}
