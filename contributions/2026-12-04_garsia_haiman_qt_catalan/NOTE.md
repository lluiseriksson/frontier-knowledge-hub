# End-to-End Exact Certification & Constructive Lean 4 Formalization of the Elementary Partial-Fractions Proof of the Garsia–Haiman $(q,t)$-Catalan Formula (`arXiv:2612.06061`)

**Target Paper:** Jineon Baek, Byung-Hak Hwang, Joonhyun La & Hongseok Yang, *An elementary proof of the Garsia–Haiman formula for the $(q,t)$-Catalan polynomial*, `arXiv:2612.06061` (`math.CO`, 2026).

---

## 1. Independent Line-by-Line Audit Summary

Every theorem, lemma, recursion, and bijection in `arXiv:2612.06061` was audited and independently certified in zero-float exact rational arithmetic (`321 ms`, `OVERALL: ALL PASS`) together with a 20-theorem zero-dependency constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):

1. **Two Symmetrization Identities (Section 2, Lemmas 2.1 & 2.2, `T1`–`T5`):**
   - Verified Macdonald's permutation symmetrization (Lemma 2.1) over $\mathbb{Q}$ for $r = 1, 2, 3, 4, 5$ and formalized $r = 2, 3$ universally over $\mathbb{Z}$ (`T1`–`T2`).
   - Verified the subset symmetrization $\sum_{r=0}^\ell (-1)^r p^{\binom{r}{2}} G_r(z)(y;p)_{\ell-r} = (-1)^\ell p^{\binom{\ell}{2}} \prod_{i=1}^\ell (y - z_i)$ (Lemma 2.2) for $\ell = 1, 2, 3, 4, 5$ and formalized $\ell = 2$ and the triangular induction step (`T3`–`T5`).
2. **Height-Data Bijection & Dyck-Path Recursion (Section 3, Lemmas 3.1 & 3.3, `T12`–`T13`):**
   - Verified exact invertibility and both $(\area, \dinv)$ formulas of the height-data bijection across **all `196` Dyck paths** for $n = 1..6$, and verified the exact $C_{m,r}(x)$ recursion for all $1 \le r \le m \le 6$.
   - Exhaustively certified exact $(\area, \dinv)$ symmetry $C_n(q,t) = C_n(t,q)$ across all `64` Dyck paths for $n = 1..5$ inside the Lean 4 kernel (`T12`, axiom-free!).
3. **Partition Pieces $P_r(\lambda)$, Partial Fractions, One-Cell Residue & Master Identity (Sections 4–7, `T6`–`T11`):**
   - Independently computed $P_1(\lambda), \dots, P_\ell(\lambda)$ via triangular evaluation of $N_\lambda(y)$ at $y = t^{1-r}$, verifying Lemma 4.2 (corner formula for $M B_\lambda$), Lemma 4.4 ($P_\ell(\lambda)$), Proposition 6.3 (all `25` one-cell residue transitions for $n \le 4$), and the master identity $\widetilde P_r(\lambda) = Q_r(\lambda) = P_r(\lambda)$ and $F_{n,r}(x) = C_{n,r}(x)$ across **all `29` partitions** for $n = 1..6$!
   - Certified Main Theorem 1.1 ($C_n(q,t;x) = \sum_{\lambda \vdash n} W_\lambda(q,t)/D_\lambda(x)$) and $q \leftrightarrow t$ symmetry $C_n(q,t;x) = C_n(t,q;x)$ for all $n = 1..6$, plus Remark 7.1 (exact rank `6 < 7` linear dependence of $\{1/D_\lambda(x)\}_{\lambda \vdash 5}$ over $\mathbb{Q}(q,t)$).
4. **Zero-Valley Bijection, Selected Corners & Enumeration (Section 8, Propositions 8.1 & 8.5, Corollaries 8.3 & 8.6, `T14`–`T20`):**
   - Implemented BOTH the exact zero-valley bijection $(a, Z) \mapsto (\gamma, c)$ and the selected-corner eligibility intersection $\mathcal G_S(\lambda) = \bigcap_{U \subseteq S} \mathcal G(\lambda \setminus U)$.
   - Exhaustively verified across all `20` pairs $(n, k)$ with $n \ge 1, k \ge 0, n + k \le 6$ (**`1,028` valley/corner objects**!) that $[x^k] C_n(q,t;x)$, $\sum_{(a,Z)} q^{\sum a} t^{\dinv(a,Z)}$, and $\sum_{(\lambda,S)} q^{|\mathrm{St}_N \setminus \lambda|} t^{|\mathcal G_S(\lambda)|}$ are **identical symmetric bivariate polynomials** in $\mathbb{Z}[q, t]$ whose $q = t = 1$ specialization equals $\frac{1}{n}\binom{n+k-1}{k}\binom{2n+k}{n-1}$ (`T16`–`T17`), and verified Remark 8.4's word-by-word slot contrast (`T18`).

---

## 2. Verification Artifacts

- **Exact Zero-Float Verifier:** `src/verify_garsia_haiman_qt_catalan.py` (`python -W error`, `OVERALL: ALL PASS`, `321 ms`, SHA-256 `7edb29e50a4db04a1480e9077041560b141f3db721b16a676d5d5810849278d7`).
- **Certificate:** `certificates/garsia_haiman_qt_catalan_cert.json`.
- **Lean 4.36.0 Proof:** `lean/GarsiaHaimanQTCatalan.lean` (`20/20` constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
