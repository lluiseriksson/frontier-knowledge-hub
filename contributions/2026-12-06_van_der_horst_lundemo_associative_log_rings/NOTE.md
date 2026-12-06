# Associative Log Rings and Their Bimodules (van der Horst–Lundemo, `arXiv:2611.23064`)

- **Cycle:** `971`
- **Date:** `2026-12-06`
- **Paper:** *Associative log rings and their bimodules* (`NCPreLogArXivV1.tex`)
- **Authors:** Deik van der Horst, Tommy Lundemo
- **ArXiv:** `2611.23064` (`math.AT`, `math.AG`, `math.KT`)
- **Primary Lemma:** `van_der_horst_lundemo_associative_log_rings`
- **Verification:** `OVH Python (verify_van_der_horst_lundemo_associative_log_rings.py, -W error) + Lean 4.36.0 (VanDerHorstLundemoAssociativeLogRings.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Definitions & Theorems
1. **Log Crossed Modules & Associative Pre-Log Rings (`Definitions def:logcrmod`, `def:prelog`):**
   Replaces the commutative monoid of classical log geometry by a *log crossed module* $\varphi \colon M \to G$ ($G$-equivariant monoid map satisfying conjugation equivariance $\varphi(g\cdot m) = g\varphi(m)g^{-1}$ and the Peiffer identity $m m' = (\varphi(m)\cdot m') m$), equipped with an associative $G$-ring $A$ and equivariant monoid map $\alpha \colon M \to (A, \cdot)$ obeying the Peiffer law $\alpha(m)a = (\varphi(m)\cdot a)\alpha(m)$. Includes the adjoint log crossed module $\mathrm{Ad}(A) \to \mathrm{Aut}(A)$ (`ex:ada`) and permutation crossed module $\mathbb{N}^{\oplus n} \to \Sigma_n \ltimes \mathbb{Z}^{\oplus n}$ (`ex:permsymm`).
2. **Quillen Abelianization for Exact Associative Log Rings (`Theorem thm:abgrpob`):**
   Unlike the classically commutative case, abelian group objects in exact augmented associative log rings depend nontrivially on the log structure and recover left modules over the log enveloping algebra $(A, M)^e$: $\mathrm{Ab}(\mathrm{Log}^{\mathrm{ex}}_{/(A,M)}) \simeq \mathrm{LMod}((A,M)^e)$.
3. **Second Log Hochschild Cohomology & Square-Zero Classification (`Theorems thm:loghch`, `thm:pullback`):**
   Via derived/animated log rings, $\mathrm{LogDer}((A, M), J[1]) \xrightarrow{\sim} \mathrm{SqZero}^{\mathrm{ex}}((A, M), J)$, and in discrete cases $\mathrm{Ext}^2_{(A,M)^e}(A, J)$ canonically classifies exact square-zero extensions $(B, \psi \colon N \to H) \to (A, \varphi \colon M \to G)$ ($N \cong M \times_G H$) by the log bimodule $J$.
