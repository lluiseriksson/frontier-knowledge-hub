# Sweep #447 — `arXiv:2612.00880` (Pattern Recurrence Indices of Double Occurrence Words)

- **Contrib:** #430 | **OPP:** `OPP-2026-12-02-476` | **LEM:** `LEM-2026-12-02-14736`
- **Authors:** Tristan Cohen-Rider, Manda Riehl & Kaelin Wang Hu (`math.CO`)
- **Contribution:** `contributions/2026-12-02_dow_pattern_recurrence_sharp/`
- **Headline Improvements:**
  - **COMPLETE PROOF OF OPEN CONJECTURE 5.1 (`conj:two`) FOR ALL $n \ge 3$:** proves $a_{n,2} = \frac{7}{3}n^3 - 6n^2 - \frac{7}{3}n + 10$ via Canonical Maximal-Block Contraction ($2 \le s \le 4$) and exhaustive kernel-verified classification of all $8{,}937$ signed templates of size $2 \le s \le 4$, isolating **exactly 275** valid non-merging $\PI=2$ signed templates (`19` unsigned) with exact polynomial contributions $s=2: 10n-22$, $s=3: 14n^2-70n+88$, $s=4: \frac{7}{3}n^3-20n^2+\frac{173}{3}n-56$ (cross-verified directly for $n=2..16$).
  - **Boundary Uniqueness & Table 1 Audit:** proves $a_{n,n}=1$ for all $n\ge 1$ (unique word `1122...nn` via 2-symbol pair-order obstruction), audits all `1,068` leximin DOWs for $n=2..5$ matching Table 1 & Table 2, and discovers the exact sub-diagonal quartic $a_{n,n-1} = (n^4+2n^3-7n^2+28n-96)/6$ matching all Table 1 entries $n=4..9$ (`48..1268`, predicting $a_{10,9}=1{,}914$).
  - **Verification:** `verify_dow_pattern_recurrence_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `44f1823db245eb18c7d3c8dd33ca34c47d6c880fe5a1ac24a2351e887201a281`) + `DowPatternRecurrenceSharp.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
