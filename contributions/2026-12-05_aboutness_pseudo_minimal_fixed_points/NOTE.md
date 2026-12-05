# Cycle #568 — Aboutness Without Categoricity: `KFmu`, `ID1`, `KPs` Synonymy & Intrinsic Fixed Points (`arXiv:2611.37913`)

- **Paper:** *Aboutness without categoricity. On pseudo-minimal and pseudo-intrinsic fixed points.*
- **Authors:** Luca Castaldo (ILLC, Amsterdam), Mateusz Łełyk, Konstantinos Papafilippou (University of Warsaw)
- **arXiv ID:** `2611.37913` (`math.LO`, local source `papers/2611_37913/arXiv.tex`, 2450 lines)
- **Domain:** Formal Truth Theories / Logic / Computability & Admissible Set Theory

## 1. Core Theorems Audited

1. **Three-Way Definitional Synonymy (`Sec. 2`, `Tab. 1`, `Thm. 2.4`):**
   - Proves synonymy (common definitional extension) across restricted fragments of Kripke–Feferman minimality $\mathrm{rKF}_\mu(\Gamma)$, positive arithmetical inductive definitions $\mathrm{rID}_1(\Gamma)$, and small Kripke–Platek set theory $\mathrm{rKP}_s(\widehat{F}[\Gamma])$ (`\Sigma_1`-resembling $L_{\omega_1^{\mathrm{ck}}}$), with exact class correspondence:
     - `Total` $\leftrightarrow$ `Hyperelementary` $\leftrightarrow$ $\Delta_1$
     - `True` $\leftrightarrow$ `Inductive` $\leftrightarrow$ $\Sigma_1$
     - `Untrue` $\leftrightarrow$ `co-Inductive` $\leftrightarrow$ $\Pi_1$
     - $\Sigma/\Delta/\Pi_{n+1}$ ($\mathrm{KF}_\mu, \mathrm{ID}_1$) $\leftrightarrow$ $\Sigma/\Delta/\Pi_{n+2}$ ($\mathrm{KP}_s$).
   - Via $\mathbf{T}(X) = \{ s \in \mathrm{Seq} \mid s_0 \in X \land \forall i < j,\, s_i > s_j \}$ (`Lemma lem:isom between the sets of NMK`), defines an $\mathcal{M}$-definable monotone bijection inverting $\{n \mid \langle n \rangle \in \mathbf{T}(A)\} = A$.
2. **Formalized Barwise Completeness & Pseudo-Minimal Fixed Points (`Sec. 3`, `Thm. 3.1`):**
   - Formalizes Barwise Completeness Theorem in $\mathrm{rKP}_s(\Sigma_1)$ via a $\Delta_1$-definable $\omega$-order of the universe (`Lemma 3.2`) and $\Delta_2$-definable enumeration (`Cor. 3.3`), building an infinite chain of pseudo-minimal $\omega$-models of $\mathrm{KF}_\mu$ extending $\mu\mathrm{K}$ corresponding to pseudo-well-founded models with Harrison orderings above $\omega_1^{\mathrm{ck}}$.
3. **Kripke Jump Operators, Dense vs. Closed Compatibility, & `KFi` (`Sec. 4`, `Prop. 4.4`–`Cor. 4.10`, `Thm. 4.11`):**
   - For $\mathrm{K}$-dense consistent sets $Y \subseteq \mathrm{K}(Y)$, upward closure $\mathrm{UP}(Y)$ stays consistent and yields the least fixed point above $Y$ (`Cor. crl_UP-dense`); hence every intrinsic fixed point is compatible with all consistent $\mathrm{K}$-dense points (`Cor. crl_int-dense`), while `le_incons-grounded` establishes grounded rank-$0$ roots for any inconsistent $\mathrm{UP}(X)$.
   - By contrast, for a truth-teller sentence $\delta \leftrightarrow \mathrm{T}\delta \lor \mathrm{F}\delta$, $Z = \{0 \neq 0 \lor \neg\delta\}^{\mathrm{REG}}$ yields a consistent $\mathrm{K}$-closed upward closure $\mathrm{UP}(Z)$ incompatible with intrinsic fixed points containing $\delta$ (`Cor. crl_int-closed`), and any intrinsic fixed point is $\Pi^1_1$-hard (`Thm. 4.11`). Introduces axiomatic $\mathrm{KF}_i$ strictly between $\mathrm{KF}_{cs}$ and $\mathrm{KF}_\mu$, arithmetically equivalent to $\mathrm{KF}_\mu$ and non-tight.

## 2. Source Proofread Notes (`arXiv.tex`)

- Line 528: `\subsection{Synonymy of \texorpdfstring{\kfm} with ...}` is missing the second brace argument `{KFmu}` to `\texorpdfstring`.
- Line 1499: `Corllary 7.3` typo for `Corollary 7.3`.
- Lines 1724 & 2044: minor grammar slips (`put \theta_{3n+1}:=\psi_n(c) to.` and `let Y to be`).
- Line 1938: cites `\Cref{pr_canUP-DOWN}(i)` though `Proposition pr_canUP-DOWN` (ll. 1916–1922) has no `(i)` label.
- Line 2051: extra closing parenthesis in `\{ B(\ulcorner\psi(x,y))\urcorner\}`.

## 3. Verification Artifacts

- `verify_aboutness_pseudo_minimal_fixed_points.py`: Pure-stdlib zero-float verification over finite Strong Kleene Kripke-jump syntax algebras (Liar, Truth-Teller, Boolean & `T` connectives), exhaustive check of monotonicity, `UP(X)` fixed-point / consistency on dense vs. closed points (`crl_UP-dense` & `crl_int-closed` counterexample witness), `le_incons-grounded` minimal rank-$0$ witness check, and `T(X)` strictly descending sequence bijection on ordinals.
- `AboutnessPseudoMinimalFixedPoints.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
