# Cycle #505 — From Tarski to Russell: Bridging Explicit and Implicit Type Theory (`arXiv:2611.37388`)

- **Paper:** *From Tarski to Russell : Bridging Explicit and Implicit presentations of Type Theory* (`arXiv:2611.37388`)
- **Authors:** Thierry Coquand (Chalmers / Gothenburg), Raphaël Sterbac (ENS Paris-Saclay)
- **Target Definitions, Conversion Rules & Theorems Verified:**
  1. **Forgetful Translation Hierarchy (`sections/zoo.tex`):**
     Explicit Tarski-style hierarchy $\mathcal{T}_{\mathrm{GAT}} \xrightarrow{|\cdot|_T} \mathcal{T}_{\mathrm{Tarski}} \xrightarrow{|\cdot|_R} \mathcal{T}_{\mathrm{Russell}} \xrightarrow{|\cdot|_P} \mathcal{T}_{\mathrm{PTS}}$, verifying raw erasure definitions (`\U_m^n`, $T_n(a)$, $t_m^n(a)$, $\Pi^n(a,b)$ under $|\cdot|_R$; $\lambda(A,B,b)$ and $\app(A,B,c,a)$ under $|\cdot|_P$) and commutativity with de Bruijn substitutions ($\mathsf{id}, \mathsf{wk}, \circ, \alpha^+$).
  2. **Erasure Invariance Across All 7 Tarski Conversion Rules (`fig:tarski-conv`):**
     Each conversion axiom $T_n(\Pi^n(a,b)) = \Pi(T_n(a), T_n(b))$, $t_n^p(\Pi^n(a,b)) = \Pi^p(t_n^p(a), t_n^p(b))$, $T_n(\U_m^n) = \U_m$, $t_n^p(\U_m^n) = \U_m^p$, $T_n(t_m^n(a)) = T_m(a)$, $t_n^p(t_m^n(a)) = t_m^p(a)$, and $t_n^n(a) = a$ satisfies $|lhs|_R = |rhs|_R$ identically.
  3. **Cumulativity Join/Coercion Calculus (`def:join`, `ex:cumul-lam`, `lem:join-diag`, `streichT2T2'`):**
     - `ex:cumul-lam`: for $n < p$, $f_0 = \lambda(\U_n, \U_n, v_0)$ and $f_1 = \lambda(\U_n, \U_p, v_0)$ share PTS stripping $|f_0|_P = |f_1|_P = \lambda(\U_n, v_0)$ despite non-convertible types $\Pi(\U_n, \U_n) \neq \Pi(\U_n, \U_p)$, yet unify via the join coercion $\pi_{\U_n, \U_n, \U_p}(\mathrm{Id})(f_0) \equiv_{\beta\eta} \lambda(\U_n, \U_p, v_0) \equiv f_1$.
     - `mainuniverse` / `uniqueness`: terms in $\mathcal{T}_{\mathrm{Tarski}}$ with equal $|\cdot|_R$-erasure unify at the universe join $k = \max(n_0, n_1)$ via $t_{n_0}^k(u_0) = t_{n_1}^k(u_1) : \U_k$.

## Verification Artifacts
- Pure-stdlib exact AST, de Bruijn substitution, `fig:tarski-conv` normalizer & `JoinTy` coercion verifier: [verify_tarski_to_russell_tt.py](verify_tarski_to_russell_tt.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems covering erasure preservation across all 7 `fig:tarski-conv` rules, substitution commutation, `JoinTy` symmetry, and `ex:cumul-lam` coercion coherence): [TarskiToRussellTT.lean](TarskiToRussellTT.lean)
