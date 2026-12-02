# Sweep #434 — `arXiv:2612.00979` (Uniformly Prime Graphs: A Comprehensive Study)

- **Contrib:** #417 | **OPP:** `OPP-2026-12-02-463` | **LEM:** `LEM-2026-12-02-14732`
- **Authors:** Jing Zhang & Yuan Li (`math.CO`)
- **Contribution:** `contributions/2026-12-02_uniformly_prime_graphs_sharp/`
- **Headline Improvements:**
  - **Universal Mertens Stopping Law for $r$-part arithmetic Turán cuts:** proves marginal gain $(2Q_A-P_A)/(p+1)>0 \iff \prod_{q\in A}(1-1/q)>1/2$ with zero internal loss for dedicated single-prime colors; recovers $r=3$ ($83/(32\pi^2)$) and gives the **first explicit exact rational lower bound** for the open $K_5$-free / 4-colorable case $r=4$: $l_4 \ge 38{,}623{,}373/(13{,}934{,}592\,\pi^2)$ ($A_4^*=\{5..23\}$, paired with $L_4(5)=53/180$), plus $r=5$ ($A_5^*=\{7..61\}$).
  - **Random-graph sharpening (`thm:random-explicit-regimes`):** exact Legendre transform $u+e^{-u}-1 < u^2/2$ at $u=4/25$ tightens the upper regime from $c\ge 26/5$ (`5.20`) to **$c\ge 103/20$ (`5.15`)**, certified in 40-digit zero-float interval arithmetic.
  - **Kernel-certified audits:** full 15-row $K_4$-free LP (`7` uncut + `34` cut, cut sum `22410 = 8640*83/32`, stability dets `-324, -270`), $T_{10}$ obstruction on `[2385184, 2385204]`, $T_{11}/T_{12}$ CRT certs, and exact spider threshold `last_fail=163`.
  - **Verification:** `verify_uniformly_prime_graphs_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `be63aa3160cce1bed17087240371415e6d09c307bd4a1f9c5d3c4ab344fb04ff`) + `UniformlyPrimeGraphsSharp.lean` (`20/20` Lean 4.36.0 theorems, `4.47s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `13` axiom-free + `1` `[propext]`-only).
