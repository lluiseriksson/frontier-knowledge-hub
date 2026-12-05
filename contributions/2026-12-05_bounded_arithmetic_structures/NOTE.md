# arXiv:2611.39493 — Computational Complexity and Bounded Arithmetic over First-Order Structures

- **Author**: Shogo Saitou (Tohoku University)
- **arXiv ID**: `2611.39493` (math.LO / cs.CC)
- **Contribution Directory**: `contributions/2026-12-05_bounded_arithmetic_structures/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,820`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **$\mathbb{K}$-Alphabetic Turing Machines & Generalized Cook–Levin (`\EXSp{\mathbb{K}}`, `\EXS{\mathbb{K}}`)**: Formalizes Turing machines whose tape symbols and states are tuples over an arbitrary $\mathcal L$-structure $\mathbb K$ and whose transitions are parameter-free quantifier-free $\mathcal L$-definable in unit time. Proves the Cook--Levin theorem identifying $\EXSp{\mathbb K}$ as complete for $\NP[\mathbb K]$ and its Boolean restriction $\EXS{\mathbb K}$ (e.g. $\exists\mathbb R$ when $\mathbb K=\mathbb R$) as complete for $\NP[\mathbb K]\boolRestr$.
2. **Number-Sort-Free Two-Sorted Bounded Arithmetic $T + \NIA{\Gamma}$**: Introduces an alphabet sort ($\mathbb K \models T$) and string sort ($\emptyseq$, singleton, concatenation, repetition $X\times Y$, prefix $X\subseteq Y$), defining length comparison $X \le Y := \brak{c}\times X \subseteq \brak{c}\times Y$ and contiguous subword $X \lsubseteq Y := \exists Z(Z\subseteq Y \land ZX \subseteq Y)$ without a length/number sort, recovering Ferreira's binary theory for $T=\BOOL$ and real computation for $T=\RCOF$.
3. **Internalization & Provably Total Functions ($\Box^p_i[\mathbb K]$)**: Under $\forall\exists$-completeness of $T$ for $\mathbb K$, every function in $\Box^p_i[\mathbb K] = \FP[\mathbb K]^{\Sigma^p_{i-1}[\mathbb K]}$ is internalized via block projections $(X)^L_I$ in $T + \NIA{\Sigma^b_i}$.
4. **Anchored Cut Elimination & Buss Witnessing for $\forall\exists!$-Axiomatizable $T$**: Using the witnessing relation $\mu \forcesS{i} A$ and co-witnessing $\mu \forcesP{i} B$, proves every $\Sigma^b_i$-definable function of $T + \NIA{\Sigma^b_i}$ belongs to $\Box^p_i[\mathbb K]$ via $O(\tfrac{1}{2}|T|(|T|+1))$ subword quantification, $\forall\exists!$ unit-time axiom witnesses, and bounded recursion `g, f_j, h_j` for `NIA` induction cuts (`\Delta`, `\Xi_0`, `\Xi_1`).

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_bounded_arithmetic_structures.py`)**:
  - Audits all 8 universal string axioms, exact equivalence between algebraic repetition comparison `<c>×X ⊆ <c>×Y` and `len(X) ≤ len(Y)`, contiguous subword multiplicity `≤ n(n+1)/2 + 1`, and `(X)^L_I` block projection across 2,000+ strings.
  - Audits `BOOL` axioms on `{0,1}` and ordered-field `RCOF` axioms on exact `Fraction` rationals, constructs an explicit oblivious 3-tape `K`-alphabetic TM + Cook--Levin formula `\Phi_x` over exact `Fraction` tuples, and runs internalized `Comp_M` / `CompRes_M` trace construction.
  - Implements Buss witnessing (`\forcesS{1}` / `\forcesP{1}`) and induction-on-notation cut elimination (`g`, `f_j`, `h_j` from lines 962–990), confirming invariants `\Delta`, `\Xi_0`, `\Xi_1` and the non-accumulating `p_0 + p_s` size bound across all prefixes up to length 7.
- **Constructive Lean 4.36.0 (`BoundedArithmeticStructures.lean`)**:
  - 20 constructive theorems covering universal string axioms, right-cancellation, repetition length `rep`, algebraic length comparison `Pref (rep [c] X) (rep [c] Y) ↔ X.length ≤ Y.length`, subword triangular count `2 * subwordPairs n = (n+1)*(n+2)`, `BOOL` axioms, `Comp_M` tape-block bound increment, witnessing negation duality, and Buss `NIA` cut invariance & discharge (`Delta`, `Xi_0`, `Xi_1`).
