# Cycle #511 — Topological Characterization of Universally Baire Sets in ZF (`arXiv:2611.38090`)

- **Paper:** *A topological characterization of universally Baire sets in ZF* (`arXiv:2611.38090`)
- **Author:** Zihao Guo
- **Target Constructions, ZF Lemmas & Tests Verified:**
  1. **Regular-Open Separative Quotient $\rho(p) = \operatorname{int}\operatorname{cl}(\downarrow p)$ (Sec. 2):**
     - Verified on non-separative finite posets (forked & non-separative refinements) that $\{q : (\forall r \le q)(\exists s \le r)\,s \le p\}$ equals $\operatorname{int}(\operatorname{cl}(\downarrow p))$, is regular open, forms a complete Boolean algebra $\RO(\mathbb P)$, and satisfies $\rho(p) \cap \rho(p') \ne \emptyset \iff \exists r \le p, p'$.
  2. **Boolean-Valued Matrix Coding Without AC (`lem:all-reals`, Sec. 2.1):**
     - Verified padding partial forced matrices $c_{n,m}$ below $b$ via $i_{n,0} = c_{n,0} \lor \neg b$ into total partitions of unity, agreeing with $\sigma_G$ on every ultrafilter $G \ni b$.
  3. **Ambient Suprema, Remainder Exclusion & Hartogs Loop (`lem:residual`, `lem:hartogs`, Sec. 3):**
     - Constructed finite ambient complete Boolean algebras $D = \Pow(R) \times \mathbb{B}^I$ with history trees $L_C$, Baire open decompositions $U_+, U_-, O_n$, internal suprema $\sup_C H = a_t$ that strictly under-join in $D$ ($r_C(t, n) = a_t \land \neg j_C(t, n) > 0$), confirmed $r_C(t, n) \notin C$, and executed the choice-free remainder-adjunction recursion to fixed-point equality $j_C(t, n) = a_t$.
  4. **Synchronous Rank Descent & Complete Ultrametric Test (`lem:disjoint`, Sec. 4–5):**
     - Audited synchronous product-tree well-founded rank $\mathrm{rk}_S(v) = \max\{\mathrm{rk}_S(w)+1\}$ descent across forced branches and exact `Fraction` ultrametric triangle inequality $d(x, z) \le \max(d(x, y), d(y, z))$ for $d(y, z) = 2^{-k-1}$.

## Source Inspection
- Audited `Guo_Universal_Baireness_in_ZF_final.tex` (470 lines): zero spelling or macro errors observed across the full manuscript.

## Verification Artifacts
- Pure-stdlib finite poset $\RO(\mathbb P)$, Boolean-matrix real coder, Hartogs remainder loop & exact `Fraction` ultrametric verifier: [verify_universal_baireness_zf.py](verify_universal_baireness_zf.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [UniversalBairenessZF.lean](UniversalBairenessZF.lean)
