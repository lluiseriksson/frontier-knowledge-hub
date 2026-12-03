# Automatic Tubular Groups — Strip Padding, Fortified Equitable Sets & Non-Hopfian One-Relator Core (`arXiv:2612.00638`)

- **Source paper:** Daniel T. Wise (Weizmann Institute of Science), *Automatic Tubular Groups* ([arXiv:2612.00638](https://arxiv.org/abs/2612.00638), `math.GR`, 1 Dec 2026).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_automatic_tubular_groups.py` (`OVERALL: ALL PASS`, `80 ms`, SHA-256 `5262703a375aefa417437785cff9ab8ac378144032be2604c4b73859e68e522d`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/AutomaticTubularGroups.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Key Verified Results & New Quantitative Extensions

1. **Exact Strip Transversals, Unit Carries & NEW Tight Padding Constant for Wise's Non-Hopfian Group $W$ (`Section 1`):**
   - Verified supporting functionals $\ell_a(x,y) = 4x-3y$, $\ell_b(x,y) = 4y-3x$, $\ell_d(x,y) = x+y$, primitive kernels $p_a=(3,4), p_b=(4,3), p_d=(1,-1)$, unique strip coordinates ($n_a = y-x$, $n_b = x-y$, $n_d = x - \lfloor (\rho+1)/2 \rfloor$), unit-carry law $k \in \{-1, 0, 1\}$ (`1,512` exact strip/generator checks + universal Lean proof `T5`), and exact residue chains (`0->1->2->3`, `2->0 & 3->1`, `3->0`).
   - **NEW Quantitative Padding Constant for $W$ (`T8`):** While Wise establishes qualitatively that padding is bounded and tail-constant, exact enumeration across all 6 off-diagonal pairs $(e, f)$, all 4 residues, and $n \in [-25, 25]$ proves the **exact global maximum padding is `11`**, attained on `(e, f) = (a, d)` at $\rho = 0$ for EVERY $n \le -1$ (where $\sigma_a(n(3,4) - (2,2)) = (n-1)(3,4) + 2(1,1)$ increases raw length by $|p_a| + |2a+2b| = 7 + 4 = 11$), with exact tail-constancy threshold $|n| \ge 2$.
   - Verified the motivating identity $(s a^2 b)^n a = a (s a b^{-1})^n$ (`Eq. (1)`): both padded normal words have exact length `4n` (`T7`), and right-multiplication carry propagation changes at most one internal block length (only where the carry stops).

2. **General Exposed-Attachment Telescoping & Ambient Torsion Embedding (`Sections 3–4`):**
   - Formalized `Lemma 1` bounded-delay triangle (`T9`), `Lemma 8` residue-chain length bound $N(M - |s|) < M$ (`T10`), `Eq. (10)` telescoping carry-delay sum $\sum |\Delta_i| \le C(k_m - k_1) \le C B$ (`T11`), and `Eq. (11)` ambient cyclic-torsion intersection $D \mid k n_e \iff (D / n_e) \mid k$ certifying $(D H_v \oplus 0) \cap \langle E_e \rangle = \langle (D a_e, 0) \rangle$ (`T12`).

3. **Rank-Two Criteria, Non-CAT(0) Automatic Group $K$, NEW Universal Brady–Bridson Fortification & Unfortifiability (`Sections 5 & 7`):**
   - **Wise's $W$ (`T13`):** Unique ray $(\alpha, \beta, \gamma) = t(1, 1, 3)$, fortified equitable set $S = \{a, b, 3(a+b)\}$ with uniform intersection norm `4`.
   - **Non-CAT(0) Automatic Group $K$ (`Section 7.1`, `T14`, `T15`):** Verified strict octagon exposure of $(3,0), (0,3), (2,2), (2,-2)$ by $x/3, y/3, (x+y)/4, (x-y)/4$, constant norm `12` under $S_K = \{2a, 2b, a+b, a-b\}$, AND universal parallelogram-law obstruction $Q(2,2)+Q(2,-2) = 16r < 18r = Q(3,0)+Q(0,3)$ for EVERY positive-definite quadratic form.
   - **NEW Universal Fortified Equitable Set & Complete Unfortifiability Dichotomy for Brady–Bridson $B_{p,q}$ (`T16`, `T17`, `T18`):**
     - For ALL $1 \le p < q$: positive-definite CAT(0) form $Q(x,y) = x^2 + (q^2 - p^2)y^2$ (`T16`) AND **NEW explicit fortified equitable set** $S_{p,q} = \{2(q-p)a, pa+b, pa-b\}$ with strictly positive weight $2(q-p) > 0$ and uniform intersection norm `2q` on all three attachments (`T17`).
     - For ALL $p \ge q \ge 1$: proved universally that $I(pa+b, s) + I(pa-b, s) - 2 I(qa, s) = 2\max(p|v|, |u|) - 2q|v| \ge 0$, with strict surplus `2|u| > 0` for any nonzero $s = u a$, proving NO fortified equitable set exists for ANY $p \ge q$ (`T18`, generalizing Gersten's $B_{1,1}$ obstruction `T19`).
   - **One-Relator Non-Hopfian Groups $R_q$ (`Corollary 18`, `T20`):** Verified exact Klein-bottle endomorphism $\phi(x)=x^q, \phi(b)=b^q, \phi(t)=t$ for ALL odd $q = 2k+1 \ge 3$, surjectivity via explicit Bézout identity $u q + 4 v = 1$, and kernel witness $[t^{-1} x^2 t, b] \mapsto [x^2 b, b^q] = 1$.
