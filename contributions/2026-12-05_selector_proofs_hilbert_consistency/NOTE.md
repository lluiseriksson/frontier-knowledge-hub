# Cycle #525: Selector Proofs & Hilbertian Self-Verification of Consistency (`arXiv:2611.31591`)

- **Paper:** Sergei Artemov (CUNY Graduate Center), *Provability of Consistency: A New Foundational Landscape* ([arXiv:2611.31591](https://arxiv.org/abs/2611.31591), `math.LO`)
- **Source Audited:** `papers/2611_31591/ArXiv_Nov2026_new.tex` (`614` lines, full read)

## Key Mathematical Contributions
1. **Domain Separation (`Prop 3.1` / `Prop \ref{thm:strengthening}`):** Distinguishes the $\Pi_1$-sentence $\mathsf{Con}_{\mathsf{PA}} \equiv \forall x\,\neg\lc{x}(0=1)$ (which quantifies over non-standard monster codes in non-standard models) from Hilbertian numeral consistency / the serial consistency schema $\mathsf{ConS}_{\mathsf{PA}} = \{\neg\lc{n}(0=1) : n = 0,1,2,\dots\}$ (`Prop 4.3`). Over $\mathsf{PA}$, $\mathsf{Con}_{\mathsf{PA}}$ is strictly stronger than $\mathsf{ConS}_{\mathsf{PA}}$.
2. **Selector Proofs & Explicit Reflection (`Def 4.4`, `Prop 4.5`):** Realizes constructive universal statements via pairs $\langle s(x), v \rangle$ proving $\mathsf{PA} \vdash \forall x\,[\lc{s(x)} F(x)]$, which detach to every standard instance without extending $\mathsf{PA}$ ($\mathsf{PA} + \text{selector proofs} = \mathsf{PA}$).
3. **Partial Truth Selector Proof (`Prop 5.1`, `Theorem 5.2 / \ref{thm:main}`):** For each derivation code $d$, computes its syntactic $\Sigma_n$-complexity $n = n(d)$, uses $\mathit{Tr}_n$-invariance across axioms and rules of inference, and rules out $0=1$ internally within $\mathsf{PA}$.
4. **Compact vs Non-Compact Proofs (`Def 6.1`, `Lemma 6.2`, `Cor 6.3`):** Gadsby's Lemma proves compact selector proofs inside a fixed finitely axiomatized fragment $W \subset \mathsf{PA}$ collapse to $\mathsf{PA} \vdash \forall x\,F(x)$; hence G2 prohibits only *compact* internal consistency proofs while allowing non-compact $\mathit{Tr}_n$-selectors whose reflection depth grows with $n(d)$.
5. **Gerrymandered Rosser Selectors & $\Pi_1$ Verification Engine (`Sec 5.3`, `Sec 9`):** Separates genuine semantic-invariant selectors from syntactic Rosser tricks $p(x)$, and eliminates reliance on external standard-model faith for decidable $\Pi_1$ verification.

## Full TeX Source Audit (`ArXiv_Nov2026_new.tex`, `614` lines)
- **Lines 431–451 (broken LaTeX in commented `tab:comparison`):** Uses literal `G"odelian` (`"` instead of `\"`), `\mathsf{Con}{\mathsf{PA}}` (missing `_`), and single backslash `\` line breaks instead of `\\`.
- **Line 480 (missing macro/spacing):** Writes `(adoptionRGA)` unformatted.
- **Line 602 (`Sho69` key transposition):** Citation key `Sho69` references Shoenfield's **1959** paper (`7:405--407, 1959`).
- **Lines 14 vs 515–611 (`natbib` mix):** Loads `\usepackage[authoryear]{natbib}` + `\bibliographystyle{plain}` alongside a numeric `thebibliography` where only `Dieks2017` (`line 545`) supplies an `[Author(Year)]` optional key.
- **Line 375 (depth-0 definability nuance):** Lists `Sigma_n`-formula `Tr_n` uniformly starting at $n = 0$, whereas faithful partial truth evaluation still relies on $\Sigma_1$-bounded evaluation when evaluating complex primitive-recursive terms / quantifier-free witnesses (`n >= 1` for $\Sigma_n$ complexity).

## Verification Artifacts
- `verify_selector_proofs_hilbert_consistency.py`: Pure-stdlib zero-float verifier (`python -W error`) implementing non-standard extension separation (`ConS_PA` vs `Con_PA`), an explicit bounded-depth proof checker with primitive-recursive `depth(d)` and `Tr_n` invariant propagation (`Examples 1–3`, `Thm 5.2`), Gadsby compact-fragment saturation failure (`Cor 6.3`), Rosser gerrymandered selector contrast (`Sec 5.3`), and Section 9 self-certified $\Pi_1$ verification.
- `SelectorProofsHilbert.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
