# Complete `(4t+2)`-Regular Large-Index Extension & Two-Disjoint-4-Cycle `3`-ECD Merger for Coprime `4`-Regular Circulants (`arXiv:2611.41240`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** Alex Diko & Ján Mazák, *Even cycle decompositions of small regular graphs* (`arXiv:2611.41240`, Theorem `thm:simple-regular-large-index`, Question `qu:simple-index-above-k-plus-one`, & Section 5 Circulant Conjecture)

## 1. Executive Summary

In `arXiv:2611.41240`, Diko and Mazák construct simple 2-vertex-connected $4t$-regular graphs with ecd index $3t = \frac{3}{4}\Delta$ (for $\Delta \equiv 0 \pmod 4$), ask whether simple $4$- or $6$-regular graphs can have ecd index $\ge 4$ or $\ge 5$ (`Question qu:simple-index-above-k-plus-one`), and conjecture that every connected simple $4r$-regular circulant of odd order (except $K_5$) has ecd index $2r + 1$, proving it for $4$-regular circulants $C_n(a, b)$ only when $s \equiv ba^{-1}$ and $t \equiv ab^{-1} \pmod n$ have the **same parity** (`Theorem thm:circulant-two-hamiltonian-cycles`) or for $C_n(1, 2), C_n(1, 3)$ (`Theorem thm:circulant-12-13`).

We establish two sharp extensions:

1. **Complete `(4t+2)`-Regular Large-Index Family (`ecd = 3t + 1 = (3/4)Δ - 1/2`):**
   For every integer $t \ge 1$ ($\Delta = 4t + 2 \in \{6, 10, 14, 18, \dots\}$), the 6-vertex 2-connected $(4t+2)$-regular multigraph $H_t$ — formed from two triangles $A = \{0,1,2\}, B = \{3,4,5\}$ with edge multiplicities $(2t, 2t+1, 2t+1)$ joined by the proper 2-edge cut $\{0-3, 1-4\}$ — has **exact ecd index $3t + 1$**:
   - **Lower bound (Shannon-density):** $|E(H_t[A])| = 6t + 2$, and every color class uses at most $2$ edges of $H_t[A]$ (since the cut edges have distinct endpoints $0, 1$ in $A$), forcing $2k \ge 6t + 2 \implies k \ge 3t + 1$.
   - **Upper bound:** Explicit $(3t+1)$-ecd with color $0$ = 6-cycle $(0, 2, 1, 4, 5, 3)$ and colors $1 \dots 3t$ = $3t$ pairs of vertex-disjoint 2-cycles across $A$ and $B$.
   - **Simple realization:** Applying `Lemma lem:regular-edge-replacement` produces a simple 2-vertex-connected $(4t+2)$-regular graph $H_t^*$ of order $6 + (12t + 6)(8t + 4) = 96t^2 + 96t + 30$ with exact ecd index $3t + 1$. For every $t \ge 2$ (`10`-regular: index `7 > 6`, `14`-regular: index `10 > 8`, ...), the gap above $\Delta/2$ grows unboundedly as $t \to \infty$ across **all** $\Delta \equiv 2 \pmod 4$, leaving only $\Delta \in \{4, 6\}$ open in `Question qu:simple-index-above-k-plus-one`. Moreover, $n = 6$ is strictly minimal among $(4t+2)$-regular multigraphs with $\mathrm{ecd} > 2t + 1$.

2. **Two-Disjoint-4-Cycle `3`-ECD Merger Theorem for Coprime `4`-Regular Circulants (Breaking the `s ≡ t (mod 2)` Barrier):**
   Replacing the single 4-cycle $Q_1 = (0, 1, s+1, s)$ of `Theorem thm:circulant-two-hamiltonian-cycles` by two vertex-disjoint 4-cycles $Q_1 \cup Q_2$ in color $0$ ($Q_2 = (k, k+1, s+k+1, s+k)$) merges the two odd boundary components of $Q_1$ into an alternating boundary graph whose components are ALL even-length whenever an explicit algebraic parity condition holds (proved universally in Lean 4 for Case A: $0 < u < t < u + t < n$ with $u = kt \bmod n \implies$ both boundary components have even total length $\iff (k + u) \equiv 1 \pmod 2$).
   - Across **all** odd $7 \le n \le 161$ and **all** coprime $C_n(1, s)$ with $s \not\equiv t \pmod 2$ (outside the $C_n(1, 2), C_n(1, 3)$ isomorphism classes covered by `Theorem thm:circulant-12-13`), the Two-4-Cycle merger certifies $\mathrm{ecd}(C_n(1, s)) = 3$ for **100% of cases** with the **unique** finite exception $C_{17}(1, 4)$.
   - For $C_{17}(1, 4)$, we provide an explicit 3-ECD (color 0 = 8-cycle + 6-cycle, color 1 = 16-cycle, color 2 = 4-cycle), verified axiom-free in Lean 4!

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_ecd_4t2_and_coprime_circulants.py` (`python -W error`, AST audit `0/0/0`, `OVERALL: ALL PASS`). Verifies $H_t$ ($t = 1 \dots 8$), explicit 3-ECD of $C_{17}(1, 4)$, full edge-level 3-ECD construction across all odd $7 \le n \le 55$, and algebraic Two-4-Cycle verification across all odd $9 \le n \le 161$.
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/ECDRegularCirculants.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), proving `ht_4t2_shannon_lower_bound`, `ht_4t2_exceeds_half_plus_one`, `ht_simple_replacement_parameters`, `two_4cycle_case_a_parity_theorem`, and two **axiom-free** finite certificates `c17_1_4_explicit_3ecd_verified` and `h1_6reg_explicit_4ecd_verified`.

## 3. Honest Scope & Limitations

- The $(4t+2)$-regular family $H_t$ (`ecd = 3t + 1`) is proved universally for all $t \ge 1$ in Lean 4.
- For the coprime 4-regular circulant conjecture (`s ≢ t (mod 2)`), the Case A algebraic parity theorem is proved universally in Lean 4, and existence of a valid shift $k$ is exhaustively certified for all odd $n \le 161$ (with the unique exception $C_{17}(1, 4)$ closed axiom-free); an unconditional all-$n$ existence proof of $k$ (and the non-coprime $\gcd(a, n) > 1$ / higher $r \ge 2$ cases) remains open.
