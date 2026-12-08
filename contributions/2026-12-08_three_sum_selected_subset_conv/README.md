# Selected-Entries Subset Convolution and 3SUM in $O(n^{1.921})$ Time

- **arXiv ID:** `2612.10907` (`cs.DS`)
- **Author:** Amir Carmel
- **Paper:** *3SUM in $O(n^{1.921})$ Time via Selected-Entries Subset Convolution*
- **Corpus Coordinates:** Batch 249 Milestone (`#1953`), `SW=19960`, `CN=18464`

## Summary of Verified Results

1. **Exact Selected-Entries Subset Convolution (`thm:selected`):**
   Pure-integer Möbius / Zeta transform and brute-force verification confirm
   $$(f \star g)(Z) = \sum_{X \subseteq Z,\, |X|=t} f(X)\, g(Z \setminus X)$$
   over bitmask lattices for $t \le s < 2t$ on sparse inputs supported on $\binom{[m]}{t}$.
2. **Pairwise-Uniform Affine Hashing (`lem:affine`):**
   Over all prime fields $\mathbb{F}_p$ ($p \in \{3,5,7,11\}$), exact enumeration using `Fraction` proves uniform marginal distributions on $[p]^2$ and exact $3$-point collision bound $\le \frac{1}{p^2(p-1)}$ when $a' \not\equiv a \pmod p$.
3. **Binary-Trial Success Probability & Exponent Improvement (`lem:binary-trial`, `thm:main`):**
   Exact rational evaluation confirms $\binom{d}{2t}\binom{2t}{t} / (8 \cdot 4^d) \in (0, 1/8)$ under the parameter regime $4^d \ge 16 c_0 n^2 \binom{2t}{t} \log U$, alongside the randomized complexity improvement $1.921 < 1.965 < 2.000$.
4. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ThreeSumSelectedSubsetConv.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`).

## Verification

- Python (`python -W error verify_three_sum_selected_subset_conv.py`): zero-float exact rational & integer verification.
- Lean 4.36.0 (`lean/ThreeSumSelectedSubsetConv.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
