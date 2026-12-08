# Semi-random MAX-$k$-CSP in $(2 - \varepsilon)^n$ Time

- **arXiv ID:** `2612.10895` (`cs.CC`)
- **Authors:** Joseph Swernofsky, Chen Xu
- **Paper:** *Semi-random MAX-$k$-CSP in $(2 - \varepsilon)^n$ Time*
- **Corpus Coordinates:** Batch 249 Milestone (`#1954`), `SW=19961`, `CN=18465`

## Summary of Verified Results

1. **Exact Discrete Derivative Symmetry & Activation Bound (`lem:one-clause`):**
   Across exhaustive $2^k$ literal-sign flip ensembles on weighted $k$-CSP constraints ($k \in \{2,3,4\}$), exact `Fraction` enumeration proves zero-centered symmetry ($\mathbb{E}[D_{C,v}(\alpha)] = 0$ with paired opposite-sign witnesses) and exact nonzero probability $\mathbb{P}[D_{C,v}(\alpha) \ne 0] \ge 2^{1-k}$.
2. **Exact Variance-Splitter & Active Set Cardinality Bounds (`lem:splitter`, `cor:splitter`):**
   Using exact rational arithmetic (`Fraction`), verifies the Markov/counting exception cap $|\{v \in S : \VV_v(\inst \setminus \subinst) > a \VV_v(\inst)\}| \le \lfloor \frac{k|R|}{a} \rfloor$ and the surviving good-variable floor $|T_a| \ge n - \frac{2k + a}{a} |R|$ over parameter sweeps $(n, k, |R|, a)$.
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/SemirandomMaxKcspSubexp.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) covering discrete derivatives, literal-sign involution symmetry, splitter counting bounds, and exponential base savings.

## Verification

- Python (`python -W error verify_semirandom_max_kcsp_subexp.py`): zero-float exact rational & combinatorial verification.
- Lean 4.36.0 (`lean/SemirandomMaxKcspSubexp.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
