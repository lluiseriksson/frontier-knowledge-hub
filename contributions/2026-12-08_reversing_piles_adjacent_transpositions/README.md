# Reversing Piles of Two Cards by Adjacent Transpositions (`arXiv:2612.11309`)

- **Cycle:** `#1852` | **Contrib:** `#18363` | **Domain:** `math.CO` (Combinatorics)
- **Paper:** *Reversing piles of two cards by adjacent transpositions: values of OEIS A013927 up to $n=27$*, `arXiv:2612.11309`
- **Python Verifier:** [`verify_reversing_piles_adjacent_transpositions.py`](./verify_reversing_piles_adjacent_transpositions.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ReversingPilesAdjacentTranspositions.lean`](./lean/ReversingPilesAdjacentTranspositions.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Winkler Lower Bound (`Thm. bound`, OEIS A013927):** Reversing $n$ two-card piles via adjacent transpositions requires at least $a(n) \ge \left\lceil \frac{n(2n-1)}{3} \right\rceil = \left\lceil \frac{1}{3}\binom{2n}{2} \right\rceil$ moves for every $n \ge 2$.
2. **Tightness Congruence Condition (`Cor. tight`):** For $n \not\equiv 1 \pmod 3$, equality holds if and only if every pile is opened and closed once and every intermediate step is a perfect move $\bigl([\ell, h], [\ell', h']\bigr) \mapsto \bigl([\ell', \ell], [h', h]\bigr)$ ($\ell' < \ell < h$, $\ell' < h' < h$).
3. **Move Potential Balance (`Lem. balance`, `Lem. wave`):** Forward moves change potential by $\Delta\Psi = -3 + \lambda(z) + \lambda(w)$ with $\lambda \in \{0, 1/2, 1\}$ ($\Delta\Psi \in [-3, -1]$ for potential-decreasing forward steps vs $\Delta\Psi \ge 1$ on backward moves) and wave transfer $W_{ab}$ strictly shifts high cards $h_a, \dots, h_{b-1}$ one pile right.
