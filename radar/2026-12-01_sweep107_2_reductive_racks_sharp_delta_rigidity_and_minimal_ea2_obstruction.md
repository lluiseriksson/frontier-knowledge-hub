# Radar Sweep #107 — `arXiv:2611.38186` (Amir Saki & Usef Faghihi, Almost All Finite Racks and Quandles Are 2-Reductive)

- **Date:** `2026-12-01`
- **Source:** Amir Saki & Usef Faghihi, *"Almost all finite racks and quandles are 2-reductive"* (`arXiv:2611.38186`, `math.CO` / `math.GR`)
- **Contribution:** **Contribution #120** — [`contributions/2026-12-01_2-reductive-racks-sharp-delta-rigidity-and-minimal-ea2-obstruction/NOTE.md`](../contributions/2026-12-01_2-reductive-racks-sharp-delta-rigidity-and-minimal-ea2-obstruction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-129`
- **Status:** `completed_verified` (`OVERALL: ALL PASS` exact-$\mathbb{Z}/\mathbb{Q}$ SHA-256 `d12c801bc931ce4f` + Lean 4.36.0 `7/7` theorems, `2/7` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

## Key Sharpenings & Verified Results

1. **Exact Optimal Exponent $\delta_{\mathrm{sharp}}^* = \frac{2 - \log_2 3}{3}$ in `Lemma 2.1` ($4/3$-Fold Boost Over Saki–Faghihi):** Separates abelian ($2d$) vs non-abelian ($|Z(H)| \le \lfloor d/2 \rfloor$ since $Z(H)$ acts freely and non-transitively, so $(t s^t + z)^3 < 6^{st}$ strictly for all $s \ge 2, t \ge 1, st \ge 3$), lifting $\delta$ from $\delta_{\mathrm{SF}}^* = \frac{2 - \log_2 3}{4} \approx 0.103759$ (at $(2,2)$) to exact unimprovable $\delta_{\mathrm{sharp}}^* = \frac{2 - \log_2 3}{3} \approx 0.138346$ (realized sharply by all 6 configurations on $(C_3, P)$).
2. **Exact Moved-Position Identity $M_{\mathrm{off}}(m, r) = r(2m - r - 1)$ & Exponentially Squared `Lemma 3.1` Rigidity:** Slashes dominant transposition automorphism bound from $m^2 2^{-(m - 1)}$ to $\binom{m}{2} 2^{-(2m - 3)} = O(m^2 4^{-m})$ (`< 1/100` of zero-column rate for all $m \ge 12$, total non-rigid `< 1/2` for all $m \ge 10$).
3. **Strict 4-Level Inclusion Hierarchy & Exact Minimal Orders $n = 5$ (Racks) / $n = 6$ (Quandles) for Elementary Abelian $2$-Group $\Inn$ with Orbit Size $\ge 3$:** Proves exact minimum orders $n = 5$ (`V4_5`, orbits $4 + 1$) and $n = 6$ (`Q6`, orbits $4 + 1 + 1$) separating $\{\text{orbits} \le 2\} \subsetneq \{\Inn \text{ elem. ab. } 2\text{-group}\}$ with **0-axiom** Lean 4 kernel certificates.
4. **Exact `Lemma 3.2` Free-Bit Identity & $+h(h - 1) + \ell h$ Enhancement:** Formalizes $(2mh - h) + mr = mk - h$ and shows keeping new-to-new and singleton-to-new bits free adds $+h(h - 1) + \ell h$ bits while boosting the $k = 3$ decay exponent by $4/3$ ($\frac{3(2-\log_2 3)}{8} \to \frac{2-\log_2 3}{2}$).
