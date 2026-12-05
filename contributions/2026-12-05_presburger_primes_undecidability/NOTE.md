# Cycle #521 — On Presburger Arithmetic Expanded with Prime Numbers (`arXiv:2611.32977`)

- **Paper:** *On Presburger Arithmetic Expanded with Prime Numbers* (`arXiv:2611.32977`)
- **Author:** Joris Nieuwveld (Department of Computer Science, University of Oxford)
- **Target Theorems, Encoding Reductions & Number-Theoretic Lemmas Audited:**
  1. **Unconditional Undecidability of $\FO(\N; +, \PP)$ (`Theorem 1.2`, `Sec. 2`):**
     - Resolves the open Bateman–Jockusch–Woods (1993) question without assuming Dickson's conjecture by proving $\langle\N; +, \PP\rangle$ simulates Minsky counter machines (`Prop. 2.2` / `[KNO Theorem 2]`).
     - Core mechanism: a $6$-tuple $\mathbf{x} = (a, b, c, a', c', \delta)$ matches each prime $p \in [a, c]$ to a unique prime $q \in [a', c']$ with $|(p-q)-(a-a')| \le \delta$, ordering marks vs. sequence indices by signed differences $v(p) = p - \mathrm{Match}(p)$ (`Remark 2.1` sharpens the undecidable fragment to $\exists^5 \forall^* \exists^*$).
  2. **Definability of Multiplication in $\langle \N; +, \pr \rangle$ (`Theorem 1.3`, `Sec. 3`):**
     - Encodes finite initial segments of squares via the second-difference recurrence $i_3 + i_1 = 2 i_2 + 2$ anchored at $1, 4$ (`Putnam Lemma 3.1`) using the predicate $\psi_{\mathbf{x}}(i) \coloneqq 1 \le i \le k \land \pr(n+i) - \pr(r+i) \le \pr(n+1) - \pr(r+1)$, plus Remark `3.2` uniqueness of $z=1$ via $z \ne 2z = \pr(z)$.
  3. **Two-Run Lemma from Discrete Hildebrand–Maier Density (`Lemma 1.4`, `Sec. 4`):**
     - Uses Hildebrand–Maier's finite-scale box-hit lower bound $\ge c N^k$ (`Theorem 4.1`) paired with a line-intersection pigeonhole argument (`Lemma 4.2`: $\#\mathcal{H} > N^k/L + \|\mathbf{w}\|_1 N^{k-1}$) to produce two prime runs $p_0 < \dots < p_k$ and $q_0 < \dots < q_k$ realizing arbitrary permutations of $e_i = p_i - q_i$ with all $q$-gaps strictly exceeding $2\Delta$.

## Source Inspection (`main.tex`, `332` lines)
- Verified all algebraic inequalities (`lines 188, 196, 206–231, 263–301`): matching uniqueness, $c'$ elimination, second-difference square obstruction for $\{2, 3\}$, box filtering `< (c/2) N^k`, telescoping sums `|e_i - e_0 - 4kt s(i) u| < ku`, and $4k^2 t + k < 4k^2 L$ gap margin all hold strictly.
- **Minor TeX typos logged:** `"Propostion 3.6"` (line 82, missing `i`); unparenthesized subscript `$\psi_{4i,n,r}(i)$` (line 230 vs $\mathbf{x}=(k,n,r)$ on line 212); missing `"be"` in `"let \widetilde{\mathcal{H}} those"` (line 283).

## Verification Artifacts
- Pure-stdlib prime sieve (`<= 500,000`), constructive Two-Run realizations for all `32` (`k=2,3,4`) permutations, full `Prop. 2.2` counter-machine sequence decoding, square-recurrence `Theorem 1.3` witnesses, Remark `3.2`, and `Lemma 4.2` pigeonhole exhaustion (`41,717` checks): [verify_presburger_primes_undecidability.py](verify_presburger_primes_undecidability.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [PresburgerPrimesUndecid.lean](PresburgerPrimesUndecid.lean)
