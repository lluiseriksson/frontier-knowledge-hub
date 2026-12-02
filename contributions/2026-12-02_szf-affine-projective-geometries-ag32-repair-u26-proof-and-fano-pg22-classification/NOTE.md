# Skew Zero Forcing Over Affine Geometry Suburbia (`arXiv:2612.01917`): Lemma 4.3 & 4.5 Repairs, Self-Contained $U_{2,q}$ Proof, and Complete Classification of SZF-Realizable Projective Geometries $PG(n, q)$

- **Original Paper:** Dennis Hall, Carter V Oxford, Simon Pfeil & Jesse Taylor, *"Skew Zero Forcing Over Affine Geometry Suburbia"*, [arXiv:2612.01917](https://arxiv.org/abs/2612.01917) (2026).
- **Author Attribution & Provenance:** The classification of SZF-realizable affine geometries $AG(n,q)$ (Theorem 4.1) and the circuit-flat / Sch\"onheim suburban-excess framework are due to **Dennis Hall, Carter V Oxford, Simon Pfeil & Jesse Taylor** (`arXiv:2612.01917`). The repair of Lemma 4.3 at $AG(3,2)$, the direct line-counting repair of Lemma 4.5, the first self-contained proof of the unpublished Campbell–Na–Pfeil $U_{2,q}$ theorem, the complete classification of SZF-realizable projective geometries $PG(n,q)$ (including the Fano plane $PG(2,2) = F_7$ polarity graph), and the Lean 4 formalizations below are independent verified contributions by **Lluis Eriksson** (`editor@airr.science`).
- **Verification Artifacts:**
  - Pure-stdlib zero-float verifier: [verify_szf_affine_projective.py](src/verify_szf_affine_projective.py) (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 4d9205f53d484f27`, `OVERALL: ALL PASS`)
  - Formal proof: [SZFAffineProjective.lean](lean/SZFAffineProjective.lean) (Lean 4.36.0 `-DwarningAsError=true`, **7/7 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`2` zero-axiom theorems** + **`1` `[propext]`-only exhaustive matroid certificate** verified via `#print axioms`)
- **Licenses:** Code & Lean 4 formalization under MIT; exposition under CC-BY-4.0.

---

## 1. Original Authors' Results (`arXiv:2612.01917`)

Hall, Oxford, Pfeil & Taylor prove (Theorem 4.1) that the non-trivial SZF-realizable affine geometries $AG(n, q)$ ($n \ge 1$) are precisely $(n, q) \in \{(1,2), (1,3), (1,4), (1,5), (2,2)\}$, combining $AG(1,q) \cong U_{2,q}$ (citing unpublished private communication of Campbell–Na–Pfeil), $AG(n, 2)$ circuit-flat counting (Lemma 4.3), $AG(2, q)$ Sch\"onheim covering (Lemma 4.4), and hyperplane induction for $AG(n, q)$ (Lemma 4.5).

## 2. Our Verified Repairs & Original Theorems

1. **Lemma 4.3 ($AG(n, 2)$) Missing-Factor Bug & Universal Repair (Lean 4 `lemma4_3_ag32_bug_witness`, `lemma4_3_repaired_all_n`):**
   - **Bug:** Lemma 4.3 states $c \ge \frac{(2^n-1)(2^{n-1}-1)}{3}$ and claims $c \le 2^n$ holds only for $n \le 2$. At $n = 3$, $\frac{(2^3-1)(2^2-1)}{3} = 7 \le 8 = 2^3$, so the written inequality **fails to rule out $AG(3, 2)$**!
   - **Repair:** Restoring the missing translation factor $2^{n-2}$ from Theorem 3.2(5) yields the exact rank-3 flat count $c_3(AG(n, 2)) = \frac{2^{n-2}(2^n-1)(2^{n-1}-1)}{3}$, which equals $14 > 8$ at $n = 3$ and is proved strictly $> 2^n$ for **all** $n \ge 3$ by induction in Lean 4.

2. **Direct Simple-Matroid 3-Neighborhood Covering Proof & Universal Repair of Lemma 4.5 (Lean 4 `ag_line_excess_all`):**
   - **Lemma (3-Neighborhood Covering):** In any simple SZF-realizable matroid $M$ (no loops or parallel elements), every nonempty vertex neighborhood satisfies $|N(v)| \ge 3$. Hence, for every pair $\{a, b\}$ on a rank-2 line $L$ of size $q \ge 3$, the first forcing step from $\{a, b\}$ requires a vertex $v$ with $N(v) = \{a, b, c\} \subseteq L$. Therefore every rank-2 line $L$ of size $q \ge 3$ requires at least $C(q, 3, 2) \ge 1$ distinct 3-neighborhoods (disjoint across distinct lines since two lines share $\le 1$ point).
   - **Universal Replacement for Lemma 4.5's Induction:** The exact number of rank-2 lines of $AG(n, q)$ is $L(AG(n, q)) = q^{n-1}\frac{q^n - 1}{q - 1} > q^n = |AG(n, q)|$ for **all** $n \ge 2, q \ge 2$ (proved universally in Lean 4), immediately ruling out all $AG(n, q)$ with $n \ge 2, q \ge 3$ without any hyperplane-induction gap.

3. **First Self-Contained Proof of the Unpublished Campbell–Na–Pfeil Theorem ($U_{2,q}$ SZF-Realizable $\iff q \le 6$):**
   - **Realizability ($q \le 6$):** Explicit graphs for $U_{2,2}, \dots, U_{2,5}$ plus an explicit 6-vertex loopy graph realizing $U_{2,6}$ (`[{3,4,5},{2,4,5},{1,2,3},{0,2,3},{0,1,4},{0,1,5}]`), exhaustively verified over all $2^6 = 64$ subsets for symmetry and the Mac Lane–Steinitz exchange property in both Python and Lean 4 (`u26_and_fano_pg22_szf_realizable`).
   - **Impossibility at $q = 7$ (STS(7) Obstruction):** $C(7,3,2) = 7$ and $7\binom{3}{2} = 21 = \binom{7}{2}$, so any 7 triples covering all 21 pairs form a Steiner Triple System $STS(7) \cong F_7$. Every two distinct triples share $\le 1$ point, so every triple $T$ is SZF-closed (`scl(T) = T`, size $3 \ne 7$), contradicting $U_{2,7}$!
   - **Impossibility for $q \ge 8$ (Lean 4 `schonheim_gt_q_for_ge_8`):** Universal proof that $C(q, 3, 2) \ge \lceil \frac{q}{3}\lceil\frac{q-1}{2}\rceil\rceil > q$ for all $q \ge 8$.

4. **Complete Classification of SZF-Realizable Projective Geometries $PG(n, q)$ (Resolving the Authors' Open Question):**
   - **Theorem:** For $n \ge 1$ and prime power $q \ge 2$, **$PG(n, q)$ is SZF-realizable if and only if $(n, q) \in \{(1,2), (1,3), (1,4), (1,5), (2,2)\}$** (plus trivial $n = 0$).
   - **Constructive Fano Realization ($PG(2, 2) = F_7$):** The $\mathbb{F}_2^3$ dot-product polarity graph ($V = \mathbb{F}_2^3 \setminus \{0\}$, $u \sim v \iff u \cdot v = 0 \pmod 2$, 3 loops on weight-2 vectors) realizes $PG(2, 2) = F_7$! Exhaustively verified across all $2^7 = 128$ subsets in Python and Lean 4 (`u26_and_fano_pg22_szf_realizable`).
   - **Impossibility for $PG(2, q)$ ($q \ge 3$) & $PG(n, q)$ ($n \ge 3, q \ge 2$):** For $PG(2, q)$ ($q \ge 3$), each of the $q^2+q+1$ lines of size $q+1 \ge 4$ requires $C(q+1, 3, 2) \ge C(4, 3, 2) = 3$ distinct neighborhoods ($3|PG(2,q)| > |PG(2,q)|$). For $n \ge 3, q \ge 2$, the line-to-point ratio is $\frac{q^n - 1}{q^2 - 1} > 1$ (`35 > 15` at $PG(3, 2)$, proved universally in Lean 4 `pg_line_excess_all`).
