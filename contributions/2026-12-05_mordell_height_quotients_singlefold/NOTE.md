# Cycle #569 — Mordell Heights, Paired Pell Cutoffs, and Singlefold Diophantine Witness Transfer (`arXiv:2611.38234`)

- **Paper:** *On the proof of the Diophantine singlefold-ness conjecture: Canonical Height Quotients and Exact Witness Transfer*
- **Authors:** Domenico Cantone (University of Catania), Eugenio G. Omodeo (University of Trieste)
- **arXiv ID:** `2611.38234` (`math.NT`, local source `papers/2611_38234/From_Elliptic_Heights_to_Singlefold.tex`, 1192 lines)
- **Domain:** Number Theory / Hilbert's Tenth Problem / Diophantine Geometry & Canonical Heights

## 1. Core Results Audited

1. **Mordell Curve $E: y^2 = x^3 - 74$ Without Height Amplification (`Sec. 3.2–4`):**
   - Establishes $E(\Q) = \Z\GG$ with $\GG = (99, 985)$ (`985^2 = 970225 = 99^3 - 74`) and exact duplication formula `x(2Q) = A(A^3 + 592 B^3) / (4B(A^3 - 74 B^3))`, yielding $0 \le 2\hh(Q) - h_x(Q) \le c_E = \frac{2}{3}\log 3$, verified directly on reduced rational points $2\GG, 3\GG, 4\GG, \dots$ (`2\GG = (96118209/1970^2, 940044063073/1970^3)`).
   - Eliminates height amplification and sign-torsion translates via the orientation test $W(Q+\GG) > W(Q)$ (`\ord = {j\GG : j >= 0}`) and explicit height window $K = 10$ (`9 < 10 < 1089`, i.e., `3c_E < \log K < 2a - 3c_E`), uniquely selecting $R = k^2 \GG$ and polynomial exponent `l = 492` (`2^{491} < 206^{64} < 2^{492}`).
2. **Paired Pell Equations & Matiyasevich's Exact Quotient (`Sec. 5`, `Lem. 5.1`, `Lem. 5.2`, `Prop. 5.3`):**
   - Verifies exact Pell recurrence $y_{i+2}(A) = 2A y_{i+1}(A) - y_i(A)$, $y_i(A) \equiv i \pmod{A-1}$, $(2A-1)^{i-1} \le y_i(A) \le (2A)^{i-1}$, and Matiyasevich quotient $b^n = c \iff c = y_{n+1}(bu+1) \mathbin{\mathrm{div}} y_{n+1}(u)$ (`u = 108` example: `81745636 // 10077264 = 8`), plus the false-witness counterexample at `u = 3, v = 36` violating $v < (2u-1)^{u-1} = 25$.
3. **General Height Reduction & Higher-Rank Canonical Cyclic Quotients (`Thm. 6.3`, `Thm. 6.5`):**
   - Binomial finite differences $\Delta^h p(j)$ (`h = d - 2`) plus symmetrization reduce any even-degree polynomial logarithmic height to quadratic $a j^2 + O(1)$.
   - For arbitrary positive rank Abelian groups (`Thm. 6.5`), Schur-complement quadratic height $a = q(\bar{P}_1) - h^t M^{-1} h > 0$ and transverse $F_2 / F_3$ finite box comparisons recover a singlefold cyclic quotient (`q(j,m,n) = j^2 + 10m^2 + 18mn + 10n^2` counterexample showing coordinate neighbors alone miss `(0,1,-1)` -> `2`; Cremona `389a1` short Weierstrass transformation `Y^2 = X^3 - 3024 X + 46224`).
4. **Exact Witness Multiplicity Transfer (`Thm. 7.2`, `Thm. 7.3`):**
   - Shared single cutoff for finite conjunctions $\bigwedge_{i=1}^m b_i^{n_i} = c_i$ gives a bijection onto $\{(v,\vz) \in \mathcal{B}_t : v > \Lambda\}$, avoiding $k^m$ witness blowup on $k$-bounded families.

## 2. Verification Artifacts

- `verify_mordell_height_quotients_singlefold.py`: Pure-stdlib zero-float exact integer/rational verification of $E: y^2 = x^3 - 74$ chord-tangent group arithmetic through $8\GG$, coprime numerator/denominator heights, $[1/10, 10]$ squaring/multiplication window uniqueness, Pell congruence/quotient identities (`b=2,3` across false/true candidates), `2^{491} < 206^{64} < 2^{492}` exact exponent bound, false-cutoff `v=36 >= 25` exclusion, rank-3 `F_2` box counterexample, and Cremona `389a1` Weierstrass identity.
- `MordellHeightQuotientsSinglefold.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
