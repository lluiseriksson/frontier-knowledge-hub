# Cycle #391 — arXiv:2612.05307: Selforthogonal Algebras

- **Authors:** Finn Bauwens, Carolin Hartung, René Marczinzik, Emily Poelders, Sven Schmitz (University of Bonn)
- **Target:** `arXiv:2612.05307` (`math.RT`) — *Selforthogonal algebras*
- **Contribution Directory:** `contributions/2026-12-04_selforthogonal_algebras/`
- **Verifier:** `verify_selforthogonal_algebras.py` (pure Python stdlib, **zero floats**, exact uniserial Nakayama module resolution, `Ext^r(M, M)` restriction-map dimensions, exact `Fraction` Cartan inverses & magnitudes, exhaustive Nakayama classification check `Thm. theorem mag` & `Cor. selforthogonal global dim bound`, Euler form quadratic dichotomy `Thm. thm:main`, and Schurian idempotent corner obstruction `Prop. prop:schurian`)
- **Formalization:** `SelforthogonalAlgebras.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Resolution Quiver, Magnitude, & Uniserial Syzygies (`Lem. Mag is cycle length`, `Lem. global dim cyclic vertices`, `Prop. syzygy formula`):**
   - Exact constructive implementation of the Kupisch shift $\gamma(i) = i + c_i$, unique cycle detection in $R(A)$ (`w(C) = (\sum_{v \in C} c_v)/n = 1` for finite global dimension), exact `Fraction` Cartan matrix inversion verifying $v C_A = \boldsymbol{1}^T$ and $\operatorname{Mag}(A) = \boldsymbol{1}^T C_A^{-1} \boldsymbol{1} = p$, and minimal projective resolution truncation.
2. **Exact Classification of Selforthogonal Nakayama Algebras (`Thm. theorem mag`, `Cor. selforthogonal global dim bound`):**
   - Computed $\dim \operatorname{Ext}_A^r(M, M)$ directly from Proposition `syzygy formula` and Eq. `eq:ext` (`\operatorname{coker}(\Hom(P_{r-1}(M), M) \to \Hom(\Omega^r M, M))`) across every indecomposable module $\mathcal{M}(i, m)$.
   - Exhaustively verified Theorem `theorem mag` (`A` selforthogonal $\iff \gldim(A) < 2 \operatorname{Mag}(A)$) and Corollary `selforthogonal global dim bound` ($\gldim(A) \le n - 1$) across all $155$ valid connected Kupisch sequences tested for $n=2$ (`c_i <= 4`), $n=3$ (`c_i <= 6`), and $n=4$ (`c_i <= 5`) — covering all $80$ connected finite-global-dimension Nakayama algebras ($30$ selforthogonal, $0$ counterexamples).
3. **Key Benchmark Algebras (`Ex. example:2,3,2,3`, `Ex. 4,3,2,3`, `Ex. example:loc:rep:dir` `[2, 2]`):**
   - `[2, 3, 2, 3]`: verified $\Mag(A) = 2$, $\gldim(A) = 2 < 4$, all $10$ indecomposables satisfy $\operatorname{Ext}^r(M, M) = 0$ ($r \ge 1$) and $q_A([M]) = 1$ (selforthogonal, not acyclic / not representation-directed).
   - `[4, 3, 2, 3]`: verified $\Mag(A) = 1$, $\gldim(A) = 3 \ge 2$; $I(2) = \mathcal{M}(0, 3)$ is accidentally selforthogonal (`pdim = 3`, `Ext^r = 0`) while $S(2) = \mathcal{M}(2, 3)$ witnesses $\dim \operatorname{Ext}^3(S(2), S(2)) = 1$.
   - `[2, 2]`: verified infinite global dimension, all $4$ indecomposables are bricks (`loc. rep.-dir.`), yet $\dim \operatorname{Ext}^2(S(1), S(1)) = 1$.
4. **Euler Form Polarization Dichotomy & Schurian Corner Obstruction (`Lem. lem:euler`, `Thm. thm:main`, `Prop. prop:schurian`):**
   - Verified $q_A(m - 2b) = 2 q_A(m - b) + 2 q_A(b) - q_A(m)$ in `Fraction` / exact `Z^n` across concrete vectors, the $q_A([H]) = 2 \neq 1$ contradiction, and the $e = e_i + e_j$ corner Kronecker preprojective root family (`11` roots checked).
- **Certificate SHA-256:** `17f2a2f8b7b6f93a2363ab1a0e7073db84fcf993fc6479f1cc88dcb00667f522` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
