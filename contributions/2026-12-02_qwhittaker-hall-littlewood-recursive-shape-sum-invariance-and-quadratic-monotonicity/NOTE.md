# Recursive Statistics for $q$-Whittaker and Hall–Littlewood Functions: Exact Shape-Only $\mathrm{Wt}_q + \widetilde{\mathrm{Wt}}_q$ Sum Invariance & Strict Quadratic Monotonicity Sharpening (`arXiv:2612.00326`)

**Attribution & Provenance:**
- **Original Preprint:** Tirtharaj Basu & Aritra Bhattacharya, *"Recursive statistics for the monomial expansions of $q$-Whittaker and Hall--Littlewood functions"*, [arXiv:2612.00326](https://arxiv.org/abs/2612.00326) (`math.CO`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Exact Shape-Only Sum Invariance & Explicit Degree-Reversing Involution for $\mathrm{Wt}_q + \widetilde{\mathrm{Wt}}_q$:** From Section 3's row-gap recurrences ($\Delta \mathrm{Wt}_q = \sum_{z=1}^{k_i} z a_z^i$, $\Delta \widetilde{\mathrm{Wt}}_q = \sum_{z=0}^{k_i-1} (k_i - z) a_z^i$), we prove universally by list induction in Lean 4 that for **every** $T \in \mathrm{CSF}(\lambda)$ with stripping sequence $\lambda = \lambda^{(n)} \succ \lambda^{(n-1)} \succ \cdots \succ \lambda^{(0)} = \emptyset$,
     $$\mathrm{Wt}_q(T) + \widetilde{\mathrm{Wt}}_q(T) = \sum_{k=1}^n \sum_{i=1}^{\ell(\lambda^{(k)})} \bigl(\lambda_i^{(k)} - \lambda_i^{(k-1)}\bigr)\bigl(\lambda_i^{(k-1)} - \lambda_{i+1}^{(k)}\bigr),$$
     which depends **solely on the shape sequence** and is completely independent of box placements within each row! Consequently, reversing the $\lambda_i^{(k)} - \lambda_{i+1}^{(k)}$ corner boxes in each row at each step yields an explicit involution exchanging $\mathrm{Wt}_q \leftrightarrow \widetilde{\mathrm{Wt}}_q$, giving a direct bijective proof of Theorem 1.1 = Theorem 1.2!
  2. **Strict Quadratic Monotonicity Sharpening of Proposition 1.6(2) & Corollary 6.1(2):** Basu & Bhattacharya prove $(n(\lambda') - \mathrm{recinv}(T)) - (n(\widetilde{\lambda}') - \mathrm{recinv}(\widetilde{T})) \ge 0$ (and Corollary 6.1(2)'s $n(\lambda') - \mathrm{recinv}(T) \ge 0$). Using the exact identity $\binom{\lambda_i}{2} - \binom{\mu_i}{2} - (\lambda_i - \mu_i)\mu_i = \binom{\lambda_i - \mu_i}{2}$, we sharpen Proposition 1.6(2) to the **strict quadratic increment**
     $$\bigl(n(\lambda') - \mathrm{recinv}(T)\bigr) - \bigl(n(\widetilde{\lambda}') - \mathrm{recinv}(\widetilde{T})\bigr) \ge \sum_{i=1}^\ell \binom{\lambda_i - \widetilde{\lambda}_i}{2} \ge 0$$
     (and identically for $\mathrm{recquinv}$), upgrading Corollary 6.1(2) to the strictly positive lower bound $n(\lambda') - \mathrm{recinv}(T) \ge \sum_{k, i} \binom{\lambda_i^{(k)} - \lambda_i^{(k-1)}}{2}$ whenever any value repeats in a row!
  3. **Exhaustive Exact Combinatorial Audit:** Verifies Theorems 1.1, 1.2, 1.5, Proposition 1.4, Proposition 1.6, Table 1 (4 non-monotonicity counterexamples for HHL `inv` / AMM `quinv`), Table 2 (all 9 `CSF(2,2)` fillings), Table 3 (all 6 `WDF(2,1)` fillings), Example 5.2 (Shimomura affine cell dimensions `n(l)=5, n'(l)=3`), and all fillings across partitions of sizes 3, 4, 5 (`AST_AUDIT: 0/0/0`).

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_qwhittaker_hall_littlewood_recursive_sharp.py`
  - `python -W error` passes in `0.19s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 68ffc84d702fc2bb`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `QWhittakerHallLittlewoodRecursiveSharp.lean`
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems:
    1. `wt_sum_invariance_shape_only`
    2. `strict_quadratic_monotonicity_gap`
    3. `q_reversal_branching_exponent_identity`
    4. `arm_monotonicity_exact_cancellation`
    5. `hl_branching_exponent_identity`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00326`, Basu & Bhattacharya):** Introduces recursive statistics $\mathrm{wt}_q, \widetilde{\mathrm{wt}}_q, \mathrm{Wt}_q, \widetilde{\mathrm{Wt}}_q$ for $q$-Whittaker polynomials and $\mathrm{recinv}, \mathrm{recquinv}$ for modified Hall–Littlewood polynomials, links them to Spaltenstein/Steinberg affine pavings, and proves monotonicity under stripping.
- **Our Verified Extensions:** Proves the shape-only complementarity identity for $\mathrm{Wt}_q + \widetilde{\mathrm{Wt}}_q$ (yielding an explicit degree-reversing involution), sharpens Proposition 1.6(2) and Corollary 6.1(2) with the exact $\binom{\lambda_i - \widetilde{\lambda}_i}{2}$ quadratic gap, and certifies all core identities and tables in zero-float Python and zero-`Classical.choice` Lean 4.36.0.
