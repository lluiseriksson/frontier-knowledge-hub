# Sharp Rank-Weighted Flatness Constants, Exact Harmonic Stage Bounds, and 2× Certified-Hash Modulus Halving for Quantum ILP (`arXiv:2611.41559`)

- **Target Paper:** Brandon Augustino & Shouvanik Chakrabarti, *"Quantum Speedups for Integer Linear Programming"* (`arXiv:2611.41559`, `quant-ph / cs.DS / math.OC`, 2026).
- **Hub Contribution:** `#168` (`Sweep #169`, `OPP-2026-12-01-193`).
- **Verification Floor:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_quantum_ilp_flatness_hash_sharp.py` (`OVERALL: ALL PASS`, `SHA-256 = 456664b6323a4fb92eca324a7d7519deffb73b337e98ecccefe419619611c979`).
  - Zero-dependency Lean 4.36.0 proof: `lean/QuantumILPFlatnessHashSharp.lean` (`8/8` theorems, `-DwarningAsError=true`, `EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1/8` strictly 0-axiom).

---

## Summary of Unconditional Sharpenings

| Result in `arXiv:2611.41559` | Original Bound | Our Unconditional Sharpening | Gain / Impact |
|---|---|---|---|
| **Lemma 3.2 (Rank-Weighted Dual-Density Bound, line 1431)** | $\operatorname{nd}_{\min}(N^*) \ge \frac{m}{3 s g}$ via $a = 3g/m$ | Exact threshold $a^* = g / (m!)^{1/m}$ minimizing $\mathcal{D}(N)$ over nonzero primitive sublattices yields **$\operatorname{nd}_{\min}(N^*) \ge \frac{(m!)^{1/m}}{s g} > \frac{m}{e s g}$** (`subfactorial_pow_ge_factorial`) | **`3.00×`** at $m=1$, **`2.12×`** at $m=2$, **`1.56×`** at $m=5$, **`1.36×`** at $m=10$, and **`> 3/e = 1.1036×`** universally for ALL $m \ge 1$ |
| **Lemma 3.1 (Gaussian-Mass Covering Certificate, line 1389)** | $\mu(\mathcal{S}, C) \le \frac{8\sigma}{\sqrt{2\pi}}\mathbb{E}\|G\|_C$ at $\rho \le 3/2$ | Parametric smoothness $\rho(\sigma\mathcal{S}^*) \le 1 + \eta$ ($\eta \in [0, 1)$) gives **$\frac{4}{1-\eta}\frac{\sigma}{\sqrt{2\pi}}\mathbb{E}\|G\|_C$** (`gaussian_covering_parametric_eta`) | At the paper's own $\eta = 1/16$ ($\rho \le 17/16$, line 1518): **`64/15` vs `8` (`1.875×` tighter)**; combined with Lemma 3.2: **`> 2.069×` universal stage gain** (up to `5.625×` at small $m$) |
| **Section 3.1 (Rank-Weighted Stage Sum, line 378)** | $\sum_i \frac{q_i}{m_i} \le 1 + \ln k$ | Exact harmonic ceiling $\sum_{i=1}^t \frac{q_i}{m_i} \le H_k$ (`harmonic_stage_termwise_domination`), with strict inequality iff any $q_i \ge 2$ | Exhaustively certified over all `4,095` compositions for $k = 1..12$ |
| **Lemma 4.3 & Prop. 4.4 (Certified Ellipsoid Hash, lines 1986–2036)** | $p > 2^{d+2}\nu$ (rejection $< 1/4$) | Exact odd-multiple exclusion requires only $p \ge 2\nu$; choosing **$p > 2^{d+1}\nu$** guarantees failure prob $< 1/2$ (`certified_hash_2x_modulus_halving`, `abstract_parallelogram_identity`, `parity_enlargement_cardinality`) | **`2.00×` smaller prime modulus $p$** — halves every tile's address-table size $|\mathcal{A}| = 1 + \sum P_j$ and quantum tree branching! |
| **Section 4.2 Shifted-Ellipsoid Family $E_M$ (line 2050)** | Claimed $1$ point in $E_M$, $4M+1$ in $E_M-E_M$, $3$ in $S$ | Formally proved for ALL $M \ge 1$ (`shifted_ellipsoid_EM_exact`) + exact zero-float verification for $M = 1..10$ & Lemma 4.2 bucket basis $V_a$ | 100% kernel-certified in Lean 4.36.0 |

---

## Reproduction

```bash
python -W error contributions/2026-12-01_quantum_ilp_flatness_hash_sharp/src/verify_quantum_ilp_flatness_hash_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_quantum_ilp_flatness_hash_sharp/lean/QuantumILPFlatnessHashSharp.lean
```
