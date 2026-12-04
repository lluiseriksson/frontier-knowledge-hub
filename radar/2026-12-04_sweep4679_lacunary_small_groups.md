# Sweep #4679 — Lacunary Small Groups & Their Subgroups (`arXiv:2612.05993`, Cycle #305)

- **Date:** 2026-12-04
- **Paper:** Anna Erschler & Tianyi Zheng, *Lacunary small groups and their subgroups*, `arXiv:2612.05993` (`math.GR`)
- **Contribution:** [#4577 — `contributions/2026-12-04_lacunary_small_groups/NOTE.md`](../contributions/2026-12-04_lacunary_small_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4702` | **Lemma ID:** `LEM-2026-12-04-333315665`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`0 ms`, SHA-256 `104d7a2db580f9a0b07b9e10d4b5ce0cc88e8cdf1d0d7c7eef2ab2617c8b4b1a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Finding F1 — Radius-Halving Inconsistency Between Claim 3.1 ($k_n/2$) and Lemma 3.2 ($k_n$) (`T1`–`T2`):** Claim 3.1 (`claim:k_nBn`, line 900) was cut to $k_n/2$ so edge relators $u s v^{-1}$ stay inside $B(e, 2k_n)$, whereas Lemma 3.2 (line 886), lines 982–984, Prop 3.5 (line 1073), and Prop 4.2 (line 1214) still claim radius $k_n$.
2. **Finding F2 — Kernel Cardinality Bound $4^{J_n}$ Fails for $J_n \in \{1, 2\}$ (`T3`–`T7`):** Sharp $F_2$ ball cardinality $|B_{F_2}(e, J)| = 2\cdot 3^J - 1$ gives $5 > 4^1$ ($J=1$) and $17 > 4^2$ ($J=2$), repaired universally to $3|B| + 1 \le 4^{J+1}$ (`J >= 3` suffices for `4^J`).
3. **Finding F3 — Fixed-16 Følner Ball Threshold Fails for All Primes $p \ge 11$ (`T8`–`T12`):** Exact lamplighter box $V_{2m}$ reaches word length $(2+2\lfloor p/2 \rfloor)m - 1 > \ell/2$ at $m=\lfloor \ell/16 \rfloor$ for every odd prime $p \ge 11$ (`p=11, ell=121, m=7 => 83 > 60`), repaired by $p \le 7$ or $m \le \ell / (4(p+3))$.
4. **HNN Bass–Serre Euler Characteristic & Universal Claim 3.2 Conjugation (`T13`–`T20`):** $\chi(G_n) < 0$ already gives $\mathrm{rk}(F) \ge p \ge 2$ at $p=2, c_n=1$; universal list formalization of Claim 3.2's shift window inside $[0, \ell_n]$; Claim 3.4 $F_2$ Cheeger bounds.
