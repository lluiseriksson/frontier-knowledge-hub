# Cycle #540 — Machine-Checked Depth-Constrained Costs for Grover Attacks on AES and SHA-2

- **arXiv:** [`2611.41529`](https://arxiv.org/abs/2611.41529) ([quant-ph], November 30, 2026)
- **Author:** Konstantinos Karagiannis (Protiviti)
- **Domain:** Quantum Cryptanalysis / Fault-Tolerant Resource Estimation / Formal Verification in Lean 4
- **Slug:** `grover_depth_cost_frontier`

## Paper Summary & Audit Notes

Karagiannis formalizes depth-constrained Grover accounting under NIST `MAXDEPTH` caps ($D \in \{2^{40}, 2^{64}, 2^{96}\}$) atop DeepMind's Lean 4 `formal-quantum-computation` library:

1. **Zalka-Conditional Frontier (`Sec. 4–5`):** Treating $\mathrm{ZalkaFeasible}(S, m, R) :\iff S^2 \le m R^2$ as the single cited hypothesis and requiring $R\tau \le D$ gives:
   - No work saving: $S \le m R$; total work growth: $m S^2 \le (m R)^2$.
   - Forced parallelism lower bound: $m^\star(S,\tau,D) = \lceil (S\tau/D)^2 \rceil \le m$.
   - Gate cost & depth$\times$width lower bounds: $G(D) \ge G(\infty)\cdot S\tau/D$ and $\mathrm{DW}(D) \ge \mathrm{DW}(\infty)\cdot S\tau/D$.
   - **Constant-Factor Squaring (`Cor. 6`):** Any improvement $S_1 \le (p/q) S_2$ shrinks unconstrained work by at most $p/q$, but shrinks depth-capped $m^\star$, $G(D)$, and $\mathrm{DW}(D)$ bounds by $(p/q)^2$ while the cap binds ($S_2\tau > D$). Thus Shirobokov et al.'s best $1.22\times$ find-any constant ($m,k \ge 2$) gives $0.29$ bits unconstrained and at most $1.22^2 = 1.4884\times$ ($0.57$ bits) under MAXDEPTH, while single-target AES key search ($k=1$) gains $0$ bits.
2. **ASAP vs. Compositional Depth (`Sec. 4`):** Adds `asapDepth` and `tDepth` on wire lists; proves disjoint parallel composition yields $\max(\mathrm{asapDepth}(a), \mathrm{asapDepth}(b))$ and $\mathrm{asapDepth}(c) \le \mathrm{cDepth}(c)$.
3. **Boyar–Peralta AES S-Box & Key Schedule (`Sec. 7`):** Parses the 115-gate SLP listing (`32` AND, `79` XOR, `4` XNOR), verifies equivalence to FIPS-197 $\mathbb{F}_{2^8}$ inversion + affine transform (`0x63`) on all $256$ bytes once both input and output use consistent MSB-first bit ordering (one-sided reversal matches only $16/256$), embeds out-of-place into `Circuit 123` (`32` Toffoli + `166` CNOT + `4` X = `202` gates, `128` $T$ at $4T$ per logical AND), and counts FIPS-197 `SubWord` calls directly (`10 / 8 / 13` for AES-128/192/256 $\implies$ `200 / 224 / 276` S-boxes $\implies$ `25,600 / 28,672 / 35,328` forward S-box $T$-gates).

### Audit Cross-Checks & Limitations Noted
- The upstream paper's Lean 4.35.0 development depends on `Quot.sound` in `stmt.lean` / `depth.lean` / `SBox.lean` and `Classical.choice` in `Circuit n`. Our standalone Lean 4.36.0 artifact (`GroverDepthCostFrontier.lean`, 20 theorems) eliminates **all** non-constructive axioms (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- Using explicit `Fraction` and integer power brackets (zero floats), our Python verifier checks all 256 AES S-box values from the exact parsed Boyar–Peralta straight-line program against GF($2^8$) (`0x11B`) multiplication (`x^254` + affine `0x63`), confirms the `16/256` one-sided bit-order mismatch, verifies `(pi/4)*2^64` rounds to `14488038916154245685`, verifies all exact `m*(D)` ceilings, and checks Table 1/2/3/4 log2 bounds to within reported precision.
- Explicit scope boundary preserved from the paper: the `25,600` $T$-count covers only the forward S-box layer (no ancilla uncomputation or MixColumns/oracle comparator network), whereas Table 1 uses Langenberg–Pham–Steinwandt's full-oracle $\tau = 15{,}040$ (`log2(DW) = 87.285...` rounds to `87.28` or `87.29` depending on truncation/rounding of log2 terms).

## Verification Artifacts

- [`GroverDepthCostFrontier.lean`](GroverDepthCostFrontier.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_grover_depth_cost_frontier.py`](verify_grover_depth_cost_frontier.py): Pure-stdlib zero-float exact rational/integer verification (`python3 -W error`), deterministic SHA-256 certificate.
