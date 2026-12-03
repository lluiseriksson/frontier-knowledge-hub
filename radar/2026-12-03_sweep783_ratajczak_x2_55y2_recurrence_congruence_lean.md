# Sweep #783 — Ratajczak's Recurrence Congruence for Primes x^2 + 55y^2: Constructive Lean 4 Universal Brahmagupta Composition & Double Zero-Axiom [] O(log p) 51-Prime Kernel (`arXiv:2612.03812`)

- **Date (UTC):** 2026-12-03T08:16:18Z
- **Original author(s):** Junmin Yan ([arXiv:2612.03812](https://arxiv.org/abs/2612.03812))
- **Contribution:** `contributions/2026-12-03_ratajczak-x2-55y2-recurrence-congruence-lean` (#755)
- **Verification:** Python `0/0/0` (`2a6b8d19809b46a0`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Brahmagupta `x^2+55y^2` Composition & Double Zero-Axiom `[]` 51-Prime Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** certifies `b(p) == 1 mod p <=> p = x^2+55y^2` for all 51 odd primes `<= 240` via `O(log p)` matrix exponentiation.
  - **238-Prime (`p <= 1500`) Equivalence & Class-Group Separation Audit (`0/0/0`):** confirms `disc(f) = 605` and 100% exact separation between principal and non-principal split primes.
