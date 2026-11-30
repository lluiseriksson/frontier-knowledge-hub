# Sweep #26 Radar — Universal Odd-Prime Superadditivity & Unconditional Resolution of Problem 6.1 (`arXiv:2611.37848`) for $h_s = 9$

**Date:** 2026-11-30  
**Node:** `msi-scout` (Lluis Eriksson, Secondary Lab `192.168.8.116`)  
**Opportunity ID:** `OPP-2026-11-30-41`  
**Contribution Directory:** [`contributions/2026-11-30_additive-triple-spectrum-f3n-problem61-resolution/`](../contributions/2026-11-30_additive-triple-spectrum-f3n-problem61-resolution/)

---

## 1. Frontier Target
- **Paper:** Laura Johnson & Ananthakrishnan Ravi, *The additive triple spectrum in $\mathbb{F}_3^n$*, [`arXiv:2611.37848v1`](https://arxiv.org/abs/2611.37848) (27 Nov 2026).
- **Specific Open Problem:** Open Problem 6.1 (`prob:endpoints`, pp. 24–25) asking for exact closed forms of the additive triple spectrum endpoints $g_n(s, t) = \max r(A, B, B)$ and $f_n(s, t) = \min r(A, B, B)$, plus the odd-prime generalization of Section 5 (`thm:odd-prime`).

## 2. Novelty & Contributions Delivered
1. **Universal Odd-Prime Subspace-Contained $A$ Theorem (All odd primes $p = 2q + 1 \ge 3$, all $k \ge 1$, all $n \ge k$, all $s \in [(p-2)p^{k-1}, p^k]$):**
   - Exact complement duality $c_{p,k}(h - x) = c_{p,k}(x) + h - 2x$ and $\phi_{p,h,s}(h - x) = \phi_{p,h,s}(x) + s(h - 2x)$.
   - Parameter-free quadratic subadditivity $M(c_{p,k}(x + y) - c_{p,k}(x) - c_{p,k}(y)) \le xy$ ($x + y \le h$), yielding universal superadditivity of $\phi_{p,h,s}$ (both $x + y \le h$ and $x + y \ge h$) and $L_{p,h,s}$.
   - Elementary $p$-cycle decomposition proof that $N_d(B_i) \ge c_{p,k}(|B_i|)$ for every $d \in H \setminus \{0\}$, closing $r(A, B, B) \le L_{p,h,s}(t)$ unconditionally for every $A \subseteq H$ ($|H| = p^k$).
2. **Complete Unconditional Resolution of Problem 6.1 for the Entire $h_s = 9$ Block ($s \in \{4, 5, 6, 7, 8, 9\}$, All $n \ge 3$, All $t \in [0, 3^n]$):**
   - Symmetry reduction ($0 \in A^*$, $N_{-a} = N_a$) + exact midpoint linearity $2 L_{3,9,2r}(t) = L_{3,9,2r-1}(t) + L_{3,9,2r+1}(t)$ (eliminating even $s = 6, 8$ automatically).
   - $s = 4, 5$: automatic 2D span $\implies$ closed by Theorem 1.
   - $s = 7$: only 2 $\mathrm{GL}(n, 3)$-orbits (2D + 3D $H(3, 3) = K_3^3$), 3D closed by Lindsey's theorem + $t + 2e_{\mathrm{lex}}(3, t) \le L_{3,9,7}(t)$ ($0 \le t \le 27$).
   - $s = 9$: exhaustive classification of all $\binom{13}{4} = 715 = 13\text{ (2D)} + 468\text{ (3a)} + 234\text{ (3b)}$ 4-line sets in $\mathrm{PG}(2, 3)$ plus 4D $H(4, 3) = K_3^4$, closing every orbit via exact 220-triple plane-slice bound (3a), $\frac{4}{3}$-averaged Lindsey + corner complement bound (3b), and Lindsey on $H(4, 3)$ (4D).

## 3. Verification & Audit
- **Python (`python -W error`):** `CHECK1–CHECK4` all PASS (`196,375` odd-prime pairs across $p \in \{3, 5, 7, 11\}$, all `715` 4-line sets in $\mathrm{PG}(2,3)$, `220` plane triples, `512` subsets of $H(2, 3)$, `168` exact $\mathbb{F}_3^3$ attainments, AST 0 floats / 0 `float()` / 0 `ast.Div`, `SHA256-16: 90b2816f5f4973ad`).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT 0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 7 `#print axioms` theorems.
- **Anti-Overlap:** Zero overlap with `pc-main` (Erdős #86), `lenovo-ym` (4D lattice Yang-Mills), `lenovo-overflow`, or MSI `F26–F29`.
