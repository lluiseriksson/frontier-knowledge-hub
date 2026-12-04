# Sweep #3780 — Proof Audit, Sharp Height Repair, $2^9$-Matrix Exhaustion & Explicit Lower Bounds on $C(K)$ for Sums of Three Units in Cyclic Cubic Fields (`arXiv:2612.05968`)

- **Date:** 2026-12-04
- **Paper:** Carina Premstaller, Jan Vondruška & Volker Ziegler, *On integers that are representable as the sum of three units*, `arXiv:2612.05968` (`math.NT`)
- **Contribution:** [#3679 — `contributions/2026-12-04_sum_three_units_cubic_galois/NOTE.md`](../contributions/2026-12-04_sum_three_units_cubic_galois/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3803` | **Lemma ID:** `LEM-2026-12-04-333315646`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`311 ms`, SHA-256 `2c9f7370fed468b3e38a8b6834a1ea6c3e2d4dd8471420958177bc969bf895fe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Audit Finding F1 (Broken Proof Step in Lemma 2.2 + 2x Sharper Repair):** Exhibits explicit counterexample $\alpha = 2^{-100} \in \mathbb{Q}$ where the authors' unit-only assumption $\sum_i \log|\alpha^{(i)}| = 0$ fails ($100\ln 2 > 69.31 > 2\pi < 6.29$), and supplies the unconditional repair via $h(\alpha) = h(\alpha^{-1})$ tightening the constant 2x from $2(\pi+1)$ to $(\pi+1)$.
2. **Audit Closures F2–F4 (Case B/II Non-Vanishing & Exhaustive $512$-Matrix Classification):** Closes the unchecked non-vanishing of $c_1 = 1-b^{(2)}, c_2 = a^{(1)}b^{(3)}-1, c_3 = (1-a^{(2)})b^{(1)}$ in Case B $\to$ Case II (showing $c_i=0$ forces a vanishing 2-term subsum of `(eq-u12)`), verifies all `10` 2-term subsums of `(eq-red-I)` expand to 2- or 3-term subsums of `(eq-u12)`, and kernel-certifies all `512` binary $3\times 3$ matrices (`51` valid = `45` wt-5 + `6` wt-6 = `9` Case A + `42` Case B only, `0` unclassified).
3. **Concrete Effective-Constant Lower Bounds on $K_7$ ($\Delta=49$) & $K_9$ ($\Delta=81$):** Exact search over `882` units per field yields explicit mixed-norm non-conjugate witnesses up to $n = 232$ (and non-box-trace $n = 111$, so $C(K_7) \ge 111$) in $K_7 = \mathbb{Q}(2\cos(2\pi/7))$ and $n = 107$ (non-box-trace, so $C(K_9) \ge 107$) in $K_9 = \mathbb{Q}(2\cos(2\pi/9))$, plus universal Shanks simplest-cubic unit witnesses and unbounded trace sequences (`Tr(eps^12) = 1186, 2109`).
