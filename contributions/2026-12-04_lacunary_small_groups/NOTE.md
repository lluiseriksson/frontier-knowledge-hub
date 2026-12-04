# Audit & Constructive Formalization — `arXiv:2612.05993`

- **Target paper:** Anna Erschler and Tianyi Zheng, *"Lacunary small groups and their subgroups"* (`arXiv:2612.05993`, `math.GR`, December 2026)
- **Audit Scope:** Full inspection of source `Lacunary_Nov_30.tex` (2,193 lines), exact pure-stdlib rational (`Fraction` / `int`) certification, and 20-theorem constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Verified Findings & Errata

### Finding F1 — Radius-Halving Inconsistency Between Claim 3.1 (Line 900) and Lemma 3.2 (Line 886)
- **Defect:** On December 1, the authors reduced Claim 3.1 (`claim:k_nBn`, line 900) from ball radius $k_n$ to **$k_n/2$** because verifying matching edges between length-$r$ vertices $u,v$ yields relators $u s v^{-1}$ of length $\le 2r + 1$, which fits inside the injectivity hypothesis $\ker(q_n) \cap B_{G_{n-1}}(e, 2k_n) = \{e\}$ when $r \le \lfloor k_n/2 \rfloor$ ($2\lfloor k_n/2 \rfloor + 1 \le 2k_n$), whereas $r = k_n$ reaches $2k_n + 1 > 2k_n$ (`T1`–`T2`).
- **Stale propagation:** Lemma 3.2 (`lem:GnGn+1`, line 886), its summary (lines 982–984), Proposition 3.5 (`lacdiffusive`, line 1073), and Proposition 4.2 (`fastslow`, line 1214) still state metric-ball coincidence / injectivity radius $k_n$ ($k_{n+1}$, $k_{i+1}$) instead of $\lfloor k_n/2 \rfloor$ ($\lfloor k_{n+1}/2 \rfloor$, $\lfloor k_{i+1}/2 \rfloor$). Proposition 3.5 survives since $\ell_n < k_{n+1} \implies \ell_n/2 < k_{n+1}/2$, and Proposition 4.2 survives if $\lfloor k_{i+1}/2 \rfloor - 1 \ge F(m)$ (or scaling $k_n$ by $2$).

### Finding F2 — Kernel Cardinality Bound $4^{J_n}$ Fails for $J_n \in \{1, 2\}$ (Prop 4.2 Line 1149)
- **Defect:** Line 1149 states that a kernel of diameter $J_1$ (with typo subscript $4^{J_n}$) in a $2$-generated group has cardinality $\le 4^{J_1}$. In the Cayley graph on $\{b_0^{\pm 1}, t^{\pm 1}\}$ (degree $4$), $|B_{F_2}(e, J)| = 2\cdot 3^J - 1$ (`T3`).
- **Counterexamples (`T4`):** $J = 1 \implies |B_{F_2}(e, 1)| = 5 > 4^1 = 4$, and $J = 2 \implies |B_{F_2}(e, 2)| = 17 > 4^2 = 16$ ($2\cdot 3^J - 1 \le 4^J$ holds iff $J=0$ or $J \ge 3$).
- **Repaired bound (`T5`):** $2\cdot 3^J - 1 \le \frac{4^{J+1}-1}{3}$ for all $J \ge 0$, and line 1235 dominance $4^{J_n}\cdot 2m < 4^m$ still holds for step $i \ge 2$ (`T7`).

### Finding F3 — Fixed-$16$ Følner Containment Threshold Fails for Every Prime $p \ge 11$ (Prop 4.2 Line 1230)
- **Exact Følner box (`T8`):** In $\mathbb{Z} \wr \mathbb{Z}/p\mathbb{Z}$, $V_{2m} = \{(f, x) : \mathrm{supp}(f) \subseteq [0, 2m-1], x \in [0, 2m-1]\}$ has $\#V_{2m} = 2m\,p^{2m}$, $\#\partial V_{2m} = 2\,p^{2m}$ (ratio $1/m$), matching line 1138's $2mp^{2m}$.
- **Failure for $p \ge 11$ (`T9`–`T11`):** Setting all $2m$ lamps to $\lfloor p/2 \rfloor$ requires word length $\ge (2m-1) + 2m\lfloor p/2 \rfloor = (p+1)m - 1$ (odd $p$). At line 1230's $m \le \ell_i^{(1)}/16$, e.g. $p=11, \ell=121, m=7$, max length is $83 > 60 = \lfloor \ell/2 \rfloor$ (likewise $p=13 \implies 129 > 84$, $p=17 \implies 305 > 144$).
- **Repair (`T12`):** Either take $p \le 7$ or strengthen line 1230 to $m \le \ell_i^{(1)} / (4(p+3))$.

### Finding F4 — HNN Bass–Serre Rank & Universal Claim 3.2 Word Conjugation (`T13`–`T20`)
- **HNN Euler characteristic (`T13`–`T14`):** $\chi(G_n) = \frac{1}{|W_n|} - \frac{1}{|W_n^+|} < 0$ for every prime $p \ge 2$ (`rk(F) \ge p \ge 2` even at $p=2, c_n=1$, showing the draft comment on line 842 wasn't needed).
- **Universal Claim 3.2 word conjugation (`T15`–`T18`):** Proved unconditionally in Lean 4 for all `xs : List Int` that balanced step-sum words (`sumInt = 0`, `sumAbs <= 2*ell`) keep every conjugate subword offset inside $[0, \ell_n]$.
- **Claim 3.4 isoperimetry (`T19`–`T20`):** Verified $|S_{F_2}(R)| / |B_{F_2}(R)| > 2/3$ strictly for all $R \ge 1$ and $h_0(I) = \frac{1}{6(2I-1)}$.

---

## Verification Evidence
- **Zero-float Python verifier:** `src/verify_lacunary_small_groups.py` (`python -W error`) -> `OVERALL: ALL PASS`, `ELAPSED_MS: 0`, SHA-256 `104d7a2db580f9a0b07b9e10d4b5ce0cc88e8cdf1d0d7c7eef2ab2617c8b4b1a`.
- **Lean 4.36.0 proof:** `lean/LacunarySmallGroups.lean` (`lean -DwarningAsError=true`) -> 20/20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
