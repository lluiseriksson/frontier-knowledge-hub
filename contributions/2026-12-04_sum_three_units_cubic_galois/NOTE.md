# Sums of Three Units in Cyclic Cubic Fields — Proof Audit, Sharp Height Repair & Arithmetic Lower Bounds (`arXiv:2612.05968`)

**Source:** Carina Premstaller, Jan Vondruška & Volker Ziegler, *On integers that are representable as the sum of three units*, `arXiv:2612.05968` (`math.NT`).

## Summary of Audited Findings, Proof Repairs & Concrete Lower Bounds

We perform a complete algebraic, combinatorial, and arithmetic audit of `arXiv:2612.05968` using a pure-stdlib zero-float exact verifier ([verify_sum_three_units_cubic_galois.py](src/verify_sum_three_units_cubic_galois.py)) and a 20-theorem zero-dependency constructive Lean 4.36.0 proof ([SumThreeUnitsCubicGalois.lean](lean/SumThreeUnitsCubicGalois.lean), `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

1. **Finding F1 — Broken Proof Step in Lemma 2.2 (`lem:mod-height`) & 2x Sharper Repaired Bound:**
   - The authors' proof of Lemma 2.2 (lines 201–210) relies on $\sum_{i=1}^d \log|\alpha^{(i)}| = 0$ for arbitrary $\alpha \in K \setminus \{0\}$, which holds **only when $|N_{K/\mathbb{Q}}(\alpha)| = 1$** (units), yet Lemma 2.2 is applied to non-units ($a_2/a_1$ in Lemma 3.2 with $b = 1 + a$ in Lemma 5.2 and $c_i$ in Case II).
   - **Explicit Counterexample to the Proof Step (`T9`):** For $\alpha = 2^{-100} \in \mathbb{Q}$ ($d = 1$), $|\log \alpha| / d = 100 \log 2 > 69.31$, whereas the authors' intermediate upper bound $\frac{2}{d}(\sum_i \max\{0, \log|\alpha^{(i)}|\} + \pi) = 2\pi < 6.29$ is strictly false!
   - **Repaired Proof & 2x Improvement (`T10`):** By Weil-height inversion invariance $h(\alpha) = h(\alpha^{-1})$, both $\frac{1}{d}\log|\alpha| \le h(\alpha)$ and $\frac{1}{d}(-\log|\alpha|) \le h(\alpha^{-1}) = h(\alpha)$, so $\frac{|\log|\alpha||}{d} \le h(\alpha)$ unconditionally. Adding $|\arg \alpha| \le \pi$ gives
     $$h_m(\alpha) \le h(\alpha) + \frac{\pi}{d} \le (\pi + 1)\max\{1, h(\alpha)\},$$
     repairing the proof for all $\alpha \in K \setminus \{0\}$ while improving the constant by a factor of $2$.
2. **Findings F2 & F3 — Algebraic Closure of Unchecked Non-Vanishing Hypotheses in Section 5 (`T6`, `T7`, `T8`):**
   - **(F2, Case B $\to$ Case II, lines 738–750):** Eliminating $u_1, u_2$ via $a^{(1)} = u_1^{(1)}/u_2^{(3)}$ and $b^{(1)} = u_2^{(1)}/u_3^{(3)}$ from `(eq-red-I)` yields $c_1 u_3^{(1)} + c_2 u_3^{(2)} + c_3 u_3^{(3)} = 0$ with
     $$c_1 = 1 - b^{(2)}, \qquad c_2 = a^{(1)} b^{(3)} - 1, \qquad c_3 = (1 - a^{(2)}) b^{(1)}.$$
     Applying Lemma 3.3 requires $c_1, c_2, c_3 \ne 0$ (never checked in the paper). We prove identically that $c_1 u_3^{(1)} = u_3^{(1)} - u_2^{(2)}$, $c_2 u_3^{(2)} = u_1^{(1)} - u_3^{(2)}$, and $c_3 u_3^{(3)} = u_2^{(1)} - u_1^{(2)}$, so any vanishing $c_i$ triggers a vanishing 2-term subsum of `(eq-u12)`, cleanly ruled out by Proposition 4.3.
   - **(F3, Case B reduced equations, lines 696–698):** All $10$ two-term subsums of `(eq-red-I)` expand identically to 2-term or 3-term subsums of `(eq-u12)`, closing the non-vanishing hypothesis of Lemma 3.3 there as well.
3. **Finding F4 — Exhaustive $2^9 = 512$ Combinatorial Classification of Section 5 (`T1`, `T2`):**
   - Across all $512$ binary $3 \times 3$ large-entry matrices $L \in \{0, 1\}^{3 \times 3}$, exactly `51` satisfy `R_i <= 2`, `C_j <= 2`, and `R_a + R_b >= 3` for all row pairs (`45` of weight `5`, `6` of weight `6`); these partition into `9` Case A (`2x2` block) + `42` Case B only (cyclic overlap), with `0` unclassified. In Case B, all `9` `(2,2)`-column support pairs partition into `3` Case I + `6` Case II.
4. **Concrete Effective Constant Lower Bounds $C(K)$ on Canonical Cyclic Cubic Fields (`T13`–`T20`):**
   - **$K_7 = \mathbb{Q}(2\cos(2\pi/7))$ ($\eta^3 + \eta^2 - 2\eta - 1 = 0, \Delta = 49$):** Exact search over `882` units $\pm \varepsilon^x \delta^y$ (`|x|,|y| <= 10`) uncovers `85` non-conjugate integer sums up to **$n = 232$** (`(227,-56,-101) + (29,81,36) + (-24,-25,65) = 232`, mixed norms `(-1,-1,+1)`), and `15` positive non-conjugate sums NOT equal to any box unit trace up to **$n = 111$** (`(-14,-20,25) + (17,48,22) + (108,-28,-47) = 111`, norms `(+1,-1,+1)`), proving $C(K_7) \ge 111$ (non-conjugate $\ge 232$).
   - **$K_9 = \mathbb{Q}(2\cos(2\pi/9))$ ($\eta^3 - 3\eta + 1 = 0, \Delta = 81$):** Finds `65` non-conjugate integer sums up to **$n = 107$** (`(117,-35,-27) + (6,-1,-2) + (-16,36,29) = 107`, norms `(-1,-1,+1)`, NOT a box unit trace!), proving $C(K_9) \ge 107$.
   - **Shanks' Simplest Cubic Family (`T19`):** Proves universally for all $a \in \mathbb{Z}$ that $\rho$ and $\rho + 1$ are units in $\mathbb{Z}[\rho]/(\rho^3 - a\rho^2 - (a+3)\rho - 1)$, yielding $(\rho+1) + (-\rho) + 1 = 2$ alongside unbounded conjugate traces (`Tr(eps^12) = 1186` in $K_7$, `2109` in $K_9$).
   - Also logs minor textual typos in Lemma 3.1 (line 256, missing `|x|,|y|` and factor `2`), Lemma 5.1 (line 555 vs 579, `C_7` vs `2 C_7`), lines 480/482 (`\log X` vs `\log U`), and lines 713/719/725 (`\log U \log A` vs `A \log U`).

## Artifacts

- Python verifier: `src/verify_sum_three_units_cubic_galois.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `2c9f7370fed468b3e38a8b6834a1ea6c3e2d4dd8471420958177bc969bf895fe`)
- Deterministic certificate: `certificates/sum_three_units_cubic_galois_cert.json`
- Lean 4.36.0 proof: `lean/SumThreeUnitsCubicGalois.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)
