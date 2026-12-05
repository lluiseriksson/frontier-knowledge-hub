# arXiv:2611.33044 — When Is Product Decoding of ECOC MAP-Consistent? Pair Structure and the $n$-vs-Rest Codes

- **Author:** Gendo Kumoi
- **arXiv:** `2611.33044` (`cs.LG`, Nov 2026; accompanied by Lean 4 mathlib project `EcocProofs`)
- **Role in Hub:** Complete classification of Error-Correcting Output Code (ECOC) MAP-consistency under noiseless true posteriors $\bm p = C^\top \vpi$: sum decoding succeeds iff $C$ is equidistant (first-moment vote balance), whereas product decoding succeeds iff $C$ has **pair structure** (full vote distribution swap-symmetry), equivalently $C$ is a union of $n$-vs-Rest codes. Excludes Hadamard codes for $M \ge 8$ with a dimension-independent worst-case reversal margin $\bar\delta \approx 0.018175$.

## Exact Verified Highlights
1. **Family Classification & Fragility (`Table 1`):**
   - Verified equidistance, Gram identity $G = \lambda I + \omega \mathbf{1}^\top + \mathbf{1}\omega^\top$, and pair structure across 10 concrete matrices: `1vR`, `2vR` ($M=6,8$), `Half-vs-Half` ($M=4,6,8$), Sylvester Hadamard ($M=4,8,16$), Paley Hadamard ($M=12$), and `logM` ($M=8$).
   - Proved Hadamard $M=4$ coincides with `HvH(4)` (pair structure holds), whereas Hadamard $M=8, 12, 16$ have **0** paired columns across all class pairs; deleting 2 rows from Paley-12 preserves equidistance ($d=6$, weights `[5]*10` or `[11]+[5]*9`), and deleting 1 column from `2vR` destroys both equidistance and pair structure.
2. **Sylvester Invisible Class & Reversal Skewness:**
   - Verified for $M=8, 16, 32$ that class $k^* = a \oplus b$ has bit $0$ identically on all columns $T_{ab}$.
   - Placing mass $1/5$ on $\{b_1, b_2, b_1 \oplus b_2\}$ yields exact moments $\langle a \rangle = 0$, $\langle a^2 \rangle = 3/25$, $\langle a^3 \rangle = 6/125 > 0$ on $M=8, 16, 32$.
3. **Pure-$\mathbb{Q}$ Root Certification of Worst-Case Reversal Margin $\bar\delta$:**
   - Using $\artanh$-log rational equivalence `((6/5 + d)/(4/5 - d))^3` vs `(8/5 - d)/(2/5 + d)`, certified in exact $\mathbb{Q}$ that `181749957 / 10^10 < deltaBar < 181749958 / 10^10` (`0.0181749957 < \bar\delta < 0.0181749958`).
4. **Constructive Binary-Ray Vandermonde Separation:**
   - Checked all 64 subsets $A \subseteq \{0,\dots,5\}$ give 64 distinct signed binary weights in $[-63, 63]$.

## Artifacts
- `verify_ecoc_sum_prod.py` — Pure-stdlib zero-float rational/integer verifier (`OVERALL: ALL PASS`, `CERT_SHA256=8a5b810ab6def97ebbc79c548cda4679753dfc4b4edd1db1717add84ac52df15`).
- `EcocSumProd.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
