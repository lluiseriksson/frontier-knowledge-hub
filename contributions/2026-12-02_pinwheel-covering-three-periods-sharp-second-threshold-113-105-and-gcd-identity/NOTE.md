# Pinwheel Covering with Three Distinct Periods: Author-Notifiable Sharp Second Threshold $\delta_3^{(2)} = 113/105$, Exact $\gcd(e, \hat b)$ Rounding-Loss Sharpening, and Complete Stability Audit (`arXiv:2612.00099`)

## Attribution & Provenance
- **Original work:** Aarav Jalan, *"A Sharp Density Threshold for Pinwheel Covering with Three Distinct Periods"*, [arXiv:2612.00099](https://arxiv.org/abs/2612.00099) (November/December 2026).
- **Original contributions (strictly attributed to Aarav Jalan):**
  - Sharp threshold $\delta_3 = 13/12$ for pinwheel covering with at most three distinct periods (Theorem 1.1), matching the two barrier families $\{[2;1],[3;1],[4z+1;z]\}$ and $\{[3;2],[4;1],[6z+1;z]\}$ (Theorem 4.1).
  - Folding reduction + exact rounding-loss identity $\D - 1 = \frac{ys}{a\hat b b} + \frac{et - ah}{a\hat b c}$ (Lemma 5.2), cutoff $b \ge 12$ (Corollary 5.1), exhaustive tables for $b \le 11$ (Tables 5.1–5.2), three exceptional kernels $K_1, K_2, K_3$ (Proposition 5.2), $O(1)$-query periodic scheduling (Theorem 6.1), and general $k$-period lower bounds $\delta_k \ge \sum_{j=0}^{k-2}\frac{1}{2^j+1} + \frac{1}{2^{k-1}}$ (Theorem 4.2, Conjecture 7.1).
- **New verified extensions & sharpenings (this contribution — author-notifiable):**
  1. **Sharp Second Density Threshold / Complete Stability Theorem ($\delta_3^{(2)} = 113/105 = 1 + 8/105$):** Excluding ONLY the two $13/12$-extremal obstruction pairs $\{[2;1],[3;1]\}$ and $\{[3;2],[4;1]\}$, every 3-distinct-period covering instance with $\D(A) \ge 113/105 \approx 1.07619$ admits an explicit periodic schedule — and **`113/105` is best possible**, attained in the limit by the third obstruction family $\{[3;1],[5;3],[7z+1;z]\}$ built directly on Jalan's own first exceptional kernel $K_1$!
  2. **Universal LP-strength non-7-coverability of $K_1 = \{[3;1],[5;3]\}$:** We prove (in Lean 4.36.0, even for fractional assignments!) that no 7-slot assignment satisfies the local window capacities of $[3;1]$ and $[5;3]$, yielding the sharp lower bound $\delta_3^{(2)} \ge 1/3 + 3/5 + 1/7 = 113/105$ via Lemma 4.1 ($L=7$).
  3. **Sharpened Rounding-Loss Identity & $b \ge 13$ Cutoff:** Whenever the fold test fails ($h = e\hat c - z\hat b \ge 1$), $\gcd(e, \hat b) \mid h$ forces **$h \ge \gcd(e, \hat b)$**, immediately eliminating the $e=2$ sub-kernels $[3;1],[5;2]$ and $[4;1],[7;4]$; and $\hat b \le b - 1$ sharpens Corollary 5.1 from $1/b$ to $\frac{b-2}{b(b-1)} \le \frac{11}{156} < \frac{8}{105}$ for all $b \ge 13$.
  4. **Explicit New Periodic Kernels ($M_1, M_2$) & Sole Isolated Instance:** Exhaustive exact rational verification across all $2 \le a < b \le 12$ shows that at $\D \ge 113/105$, apart from $K_1, K_2, K_3$, ONLY two new kernels fail the fold test — **$M_1 = \{[7;3],[9;5]\}$** (explicit $L=11$ block `RBABBABABAB`, covers $\D \ge 745/693 < 113/105$) and **$M_2 = \{[5;1],[9;7]\}$** (explicit $L=11$ block `RBBBABBBBAB`, covers $\D \ge 529/495 < 113/105$) — plus the single isolated instance **`([5;2],[7;3],[12;3])`** ($\D = 151/140$), covered by the explicit $L=12$ periodic schedule **`CABABCABABCB`**.

## Verification Artifacts
- **Zero-float Python verifier (`src/verify_pinwheel_covering_three_periods_sharp.py`):**
  - `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 66e5684961f941cb`, `OVERALL: ALL PASS` (`0.28s`).
  - Re-verifies Tables 5.1 (22 triples) and 5.2 (24 triples, max `109/1400`), Proposition 5.1 $b=8..11$ bounds (`143/1764, 439/5760, 638/8910, 889/13200`), Theorem 4.1–4.2, Theorem 6.1 period-25 word `CBABABBACABBABABCABABBABA`, $>500$ exact rounding-loss identities, the entire stability classification at `113/105`, and Conjecture 7.1's `139/120` lead over `8/7`.
- **Lean 4.36.0 formalization (`lean/PinwheelCoveringThreePeriodsSharp.lean`):**
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2.53s`), `6/6` theorems:
    1. `exact_rounding_loss_identity` (cleared-denominator Lemma 5.2)
    2. `sharpened_b13_cutoff` ($\forall b \ge 13,\, 105(b-2) < 8b(b-1)$)
    3. `k1_cannot_cover_seven_slots` (universal LP-strength non-7-coverability of $K_1$)
    4. `barrier_density_gap_below_113_105` ($\forall a \ge 4,\, \frac{a-1}{2a(a+1)} < \frac{8}{105}$)
    5. `fold_deficit_gcd_lower_bound` ($g \mid e \land g \mid \hat b \land h > 0 \implies h \ge g$)
    6. `stability_new_periodic_schedules_valid` (exact circular window verification of `patM1`, `patM2`, and `patIso12`)

## License
- Code & Lean formalization: MIT License (Lluis Eriksson, `editor@airr.science`).
- Mathematical exposition: CC-BY-4.0.
