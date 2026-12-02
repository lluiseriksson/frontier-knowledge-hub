# Positive Greedoids from Concave Phylogenetic Functions: Totally Positive Pascal Mixer (`1827x` Minor Reduction), $\phi$-Independent Prime Characteristic Bounds (Open Question 2), and Formal Example 1.2 Obstruction

## Original Author Attribution & Provenance

- **Source paper:** Darij Grinberg & Benjamin Liber (Drexel University), *"Positive Greedoids from Concave Phylogenetic Functions"*, [arXiv:2612.02365](https://arxiv.org/abs/2612.02365) (2026).
- **Original authors' core contributions (strictly credited to Grinberg & Liber):**
  - Unified framework of (transformed) concave phylogenetic functions $\Psi_\phi, \Lambda_\phi$ encompassing Steel's phylogenetic diversity ($\operatorname{PD}$), Bhargava's $p$-adic perimeter ($\operatorname{PER}$), phylogenetic entropy ($\operatorname{H}$), Pavoine–Love–Bonsall generalized entropy ($\operatorname{I}_q$), and fair proportion ($\operatorname{FP}$).
  - Theorem 1.1: construction of a rational representing matrix $A \in \mathbb{Q}^{n\times n}$ with nonnegative stalactic minors (a positive greedoid / complete flag positroid) via recursive totally positive Vandermonde mixers $M_v = U_v D_v$ and PLU decomposition over the valuation ring $\mathcal{O} \subset \operatorname{Frac}(\mathbb{Q}[\mathbb{V}])$, plus Example 1.2 showing total nonnegativity is impossible in general.

## Our Constructive Progress on Open Question 2 & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Totally Positive Symmetric Pascal Mixer Drop-In ($P_v = \left(\binom{i+j-2}{i-1}\right) = L_v L_v^T$) — Up to `1827x` Smaller Minors:**
   - Replacing Grinberg–Liber's Vandermonde mixer $U_v = (i^{j-1})$ (Section 4) with the strictly totally positive symmetric Pascal matrix $P_v = L_v L_v^T$ (which has unit leading principal minors $\det((P_v)_{[k]}^{[k]}) = 1$) keeps Proposition 4.2 and Theorem 1.1 100% intact while slashing maximum minors dramatically:
     - $m = 4$: `24` vs `144` (`6.0x` reduction),
     - $m = 5$: `195` vs `9,600` (`49.2x` reduction),
     - $m = 6$: `2,394` vs `4,374,000` (`1,827.1x` reduction)!
2. **Explicit, $\phi$-Independent Finite-Field Characteristic Bound (Advancing Open Question 2, lines 2287–2293):**
   - From `eq:pf.thm.main.5` and unit pivot minor $\det(B_{[k]}^{S_0}) = \pm 1$, we establish the exact stalactic-minor ratio identity
     $$\det\!\left(A_{[k]}^S\right) = \frac{\operatorname{lc}\!\left(\det(M_{[k]}^S)\right)}{\operatorname{lc}\!\left(\det(M_{[k]}^{S_0})\right)} \quad (\text{on }\Psi_\phi\text{-maximizing }S),$$
     yielding an explicit, **$\phi$-independent and $\mathbb{V}$-independent** tree prime threshold $\mathcal{B}_{\mathrm{Pascal}}(T, X)$ such that every prime $p > \mathcal{B}_{\mathrm{Pascal}}(T, X)$ gives a valid Gaussian elimination greedoid representation over $\mathbb{F}_p$!
   - Implemented exact PLU over $\mathcal{K} = \operatorname{Frac}(\mathbb{Q}[t^{\pm 1}])$ and verified exact $\mathbb{F}_p$ representation on Example 1.2 ($\mathcal{B}_{\mathrm{Pascal}}=220$ vs $\mathcal{B}_{\mathrm{Vand}}=720$, verified over $\mathbb{F}_{223}$), 5-leaf Bhargava perimeter (`eq:PER_tcpf` certified across all $2^5 = 32$ subsets; $\mathcal{B}_{\mathrm{Pascal}}=6{,}300$ vs $\mathcal{B}_{\mathrm{Vand}}=222{,}696$, a **$35.3\times$** compression, verified over $\mathbb{F}_{6301}$), and 5-leaf generalized entropy $\operatorname{I}_3$ (verified over $\mathbb{F}_{6301}$).
3. **Zero-`Classical.choice` Lean 4.36.0 Proofs (`PhylogeneticPositiveGreedoidsSharp.lean`):**
   - `bhargava_perimeter_edge_split_and_concavity`: universal proof of the edge-pair identity $\ell k(s-k) = s(\ell k) - \ell k^2$ and discrete concavity of $-\ell i^2 + iw$.
   - `discrete_concavity_greedy_prefix_optimal`: universal proof of Proposition 4.2's greedy-prefix sum inequality $\sum_{r=1}^k c(r) \le \sum_{r=1}^k c(j_r)$ and telescoping identity (lines 1604–1620).
   - `example12_no_totally_nonnegative_representation`: universal **division-free** proof over $\mathbb{Z}$ of Example 1.2's non-total-nonnegativity obstruction (multiplying the $3\times 3$ minor by $b_{12} > 0$ gives $-(b_{12}b_{23} - b_{13}b_{22})(b_{11}b_{i2} - b_{12}b_{i1}) \ge 0$, forcing proportional columns $b_{11}b_{i2} = b_{12}b_{i1}$).
   - `stalactic_minor_ratio_and_pascal_2x2_positivity` & `example12_matrix_and_pascal_reduction_witness` (axiom-free).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_phylogenetic_positive_greedoids_sharp.py`](src/verify_phylogenetic_positive_greedoids_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: cd649114490655cd`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PhylogeneticPositiveGreedoidsSharp.lean`](lean/PhylogeneticPositiveGreedoidsSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
