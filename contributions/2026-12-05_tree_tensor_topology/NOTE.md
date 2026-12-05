# Cycle #467 — arXiv:2611.38807 (`Learning the topology of tree tensor networks with optimal copy complexity`)

**Author:** Ofek I. Cohen (Tel Aviv University)
**Source:** [arXiv:2611.38807](https://arxiv.org/abs/2611.38807) (`main.tex`)

## Key Findings & Independent Verification

1. **X-Tree Combinatorics & Graded Greedy Learner `GOSGS(s)` (`thm:core`, `lem:counting`, `thm:largebond`):**
   - Verified across binary ($n=8$), two-hub ($n=9$), and $k_0=2$ coarsened benchmarks that internal clusters are pairwise compatible, $|\text{internals}| \le n-2$, $|\text{edges}| \le 2n-3$, and $N_T(2) = (n-1)^2$ across $35$ `(n, s)` pairs.
   - Executed an exact first-principles simulation of `GOSGS(s)`:
     - Recovering the exact $n=8$ binary tree in `5` oracle tests (`<= 49`);
     - On a two-hub $n=9$ tree (`deg 4, 3, 5`), proving `GOSGS(2)` contracts the hub-hull path precisely (`\hull{T^*}`, `36` tests), while `GOSGS(3)` (where only degree-`5` stays a hub) recovers $T^*$ in full (`62` tests);
     - Under $k_0 = 2$ size window, returning the empty star for $s = 2$ (`0` tests, validating Sec. 6.2) and recovering exact $T^{(2)}$ for $s = 4$ (`61` tests).
2. **Optimal $\Theta(\log(n/\delta)/\varepsilon_0)$ Lower-Bound Construction & Rational Exact Spectrum (`thm:lower`):**
   - Verified the quartet block spectrum across $20$ `(q, chi)` pairs (`q in {2,3,4}`, `q <= chi < q^2`): $q$ eigenvalues $(1-\varepsilon)/q$ and $M=q(q-1)$ eigenvalues $\varepsilon/M$ sum identically to $1$ with exact $\chi$-tail $(q^2-\chi)\varepsilon/M = \theta\varepsilon$.
   - Verified exact threshold $\varepsilon_{2,3} = 1/36$ for qubits with bond dimension $\chi = 3$.
3. **High-Bond `[[4, 2, 2]]_d` Stabilizer Code Construction ($d^2 \le \chi \le d^3 - 1$, `lem:F-code`):**
   - Verified over $d \in \{2, 3\}$ ($\mathbb{Z}_d$) that all $d^2$ encoded states $E\ket{a}$ are mutually orthogonal, fixed by stabilizers $X^{\otimes 4}$ and $Z^{-1}\otimes Z^{-1}\otimes Z\otimes Z$ (`-x0 - x1 + x2 + x3 = 0 mod d`), and exhibit exact Schmidt rank $= d$ across all $14$ nonempty proper cuts, certifying distance $2$.
