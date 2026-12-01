# Radar Sweep — Sidon–Ramsey & van der Waerden Bounds (`arXiv:2611.41715v1`)

- **Date:** 2026-12-01
- **Target:** E. Roldán-Pensado, M. Raggi, & T. Garibay, *Bounds for Sidon–Ramsey and van der Waerden numbers*, [`arXiv:2611.41715v1`](https://arxiv.org/abs/2611.41715) (`math.CO`).
- **Action:** Universal $0$-free Singer bound sharpening + exact Ruzsa $p(p-1)$ symmetry-collapse theorem (explaining the $\sqrt{2}$ Singer-vs-Ruzsa gap & extending Table 6 to $p \le 151$) + $g=-2$ triple-collision syzygy ($+2$ Ruzsa boost) + infinite-family $\mathbb{Z}_{27}$ cover obstruction + Lean 4.36.0 (`0 Classical.choice`).
- **Contribution:** `contributions/2026-12-01_sidon-ramsey-zero-free-singer-ruzsa-syzygies-and-z27/NOTE.md`.

## Key Findings

1. **Universal $0$-Free Singer Window Sharpening (Theorem 1.2 Improved for All $q \ge 2$):**
   - Assigning $0$ to an unused class cuts nonzero bad pairs per difference $\delta$ from $q+1$ to $q-1$, upgrading $m(m-1) \le 2q$ to $m(m-1) \le 2q + 4 + \lfloor 5/(q-1) \rfloor$ ($m \le q+1$), strictly beating $m_0$ on 12/27 prime powers $q \le 64$.
2. **Exact Order-$p(p-1)$ Ruzsa Affine Symmetry Collapse & 17 New Optimal Windows ($71 \le p \le 151$):**
   - Proves $\mathrm{Stab}_{\mathrm{Aff}}(\text{Ruzsa}(p))$ has exact order $p(p-1)$, collapsing all $v\phi(v)$ affine windows to $(p-1)\phi(p-1) < p^2$ canonical orbits $f_{g,s}(x) = x - g^{x+s}\pmod p$ (resolving the $\approx\sqrt{2}$ Singer-vs-Ruzsa gap in Open Problem 4).
   - Reproduces all 18 Table-6 Ruzsa entries ($p=3..67$) and certifies 17 new exact optimal windows for $71 \le p \le 151$ (up to $p=137: m^*=44, \SR(137)\ge 18677$; $p=151: m^*=39, \SR(151)\ge 22690$).
3. **$g = -2$ Algebraic Triple-Collision Syzygy ($+2$ Boost Over Theorem 1.2):**
   - For every prime $p \ge 5$ with $\operatorname{ord}_p(-2) = p-1$, proves $f_{-2,s}(x) = f_{-2,s}(x+1) = f_{-2,s}(x+3)$ at $(-2)^{x+s} \equiv -3^{-1}\pmod p$, saving $2(m-3)$ bad shifts and sharpening $m(m-1) < 2(p-1)$ to $m^2 - 5m + 12 < 2(p-1)$ (strictly beating $m_0$ on 13 primes $7\le p\le 151$, by $+2$ for $p \ge 29$).
4. **Infinite-Family $\mathbb{Z}_{27}$ Cover Obstruction & $\mathbb{Z}_{21}$ Failure Boundary:**
   - Generalizes Prop. 6.5 from $(17,5)$ to ALL $(27t+17, 8t+5)$ ($t\ge 0$), confirms `27/27` mod-3 avoidance in $\mathbb{Z}_9$, and exposes the sharp failure boundary at $\mathbb{Z}_{21}$ (`399/987` max 6-sets hit all 3 classes; witness `{0,1,3,7,8,10}`).

## Verification
- **Python:** `verify_sidon_ramsey_syzygies.py` (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: c96617372279a79c`, `OVERALL: ALL PASS`).
- **Lean 4.36.0:** `SidonRamseySyzygies.lean` (4/4 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
