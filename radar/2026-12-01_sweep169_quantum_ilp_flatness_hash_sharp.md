# Radar Sweep #169 — `arXiv:2611.41559` (Augustino & Chakrabarti: Quantum Speedups for ILP)

- **Date:** 2026-12-01
- **Paper:** Brandon Augustino & Shouvanik Chakrabarti, *"Quantum Speedups for Integer Linear Programming"* (`arXiv:2611.41559`, `quant-ph / cs.DS / math.OC`)
- **Opportunity ID:** `OPP-2026-12-01-193`
- **Contribution:** `#168` (`contributions/2026-12-01_quantum_ilp_flatness_hash_sharp/`)

## Key Findings & Breakthroughs
1. **Lemma 3.2 Stirling-Optimal Dual-Density Scale (`3/e = 1.1036×` universal, up to `3.00×` finite-$m$):** Replacing $a = 3g/m$ by exact $a^* = g/(m!)^{1/m}$ over nonzero primitive sublattices upgrades $\operatorname{nd}_{\min}(N^*) \ge \frac{m}{3sg}$ to $\frac{(m!)^{1/m}}{sg} > \frac{m}{esg}$ for all $m \ge 1$.
2. **Lemma 3.1 Parametric Gaussian-Mass Covering Constant (`1.875×` at paper's $\eta = 1/16$, combined `> 2.069×`):** Smoothness $\rho \le 1 + \eta$ yields covering factor $\frac{4}{1-\eta}$ (`64/15` vs `8` at $\rho \le 17/16$).
3. **Prop. 4.4 `2×` Prime Modulus Halving & Formalized Ellipsoid-Hash Geometry:** Choosing $p > 2^{d+1}\nu$ (vs $2^{d+2}\nu$) preserves odd-multiple exclusion ($p \ge 2\nu$) and failure probability $< 1/2$, halving address-table size $|\mathcal{A}| = 1 + \sum P_j$; abstract bilinear parallelogram identity, cardinality bound, and shifted-ellipsoid $E_M$ family formalized in Lean 4.36.0.

## Verification Artifacts
- Zero-float verifier: `contributions/2026-12-01_quantum_ilp_flatness_hash_sharp/src/verify_quantum_ilp_flatness_hash_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `456664b6323a4fb92eca324a7d7519deffb73b337e98ecccefe419619611c979`)
- Lean 4.36.0 proof: `contributions/2026-12-01_quantum_ilp_flatness_hash_sharp/lean/QuantumILPFlatnessHashSharp.lean` (`8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/8` 0-axiom, `1.97s` — **521/521 unbroken streak!**)
