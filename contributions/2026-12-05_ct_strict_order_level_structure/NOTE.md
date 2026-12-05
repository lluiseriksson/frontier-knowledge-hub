# Cycle #530: `C(t)` Strict Order Property via Modular Level-Structure Isogenies (`arXiv:2611.30227`)

- **Paper:** Spencer Dembner & Cole Franklin, *$\mathbb{C}(t)$ has the strict order property* ([arXiv:2611.30227](https://arxiv.org/abs/2611.30227), `math.LO`; citing GPT-6 Astra original solution, level-structure proof by the authors, November 9, 2026)
- **Source Audited:** `papers/2611_30227/sop.tex` (`483` lines, full read)

## Key Mathematical Contributions
1. **Main Theorem (`Theorem \ref{thm}`):** Proves `\Th(\bbC(t))` has the strict order property (hence is unstable) via the marked `p`-torsion elliptic isogeny relation `R((E, P), (E', P'))` (`\exists f : E \to E', f(P) = P'`).
2. **Infinite Antisymmetric Chain Without CM (`Proof of Theorem \ref{thm}`):** Fixes a non-CM elliptic curve `E / \bbC`, basis `\{P, Q_0\}` of `E[p]`, torsion tower `p Q_{i+1} = Q_i`, and quotients `E_i = E / \langle Q_i \rangle`. Canonical projections `\pi : E_i \to E_j` (`i < j`) preserve `[P_i]` and have `p \mid \deg(\pi)`; any reverse marked isogeny `f` gives `f \circ \pi = [n]` with `p \mid n^2 \implies p \mid n`, contradicting `[n] P_i = P_i \ne 0`.
3. **Uniform Interpretability via Modular Curves `Y(N)` (`Section \ref{sec:Interp}`, `Prop \ref{prop:torsion}`):** For `N \ge 3`, quotienting the universal family `\mathcal{E}(N) \to Y(N)` by `[-1]` trivializes `\mathcal{E}(N) \xrightarrow{[N]} \mathcal{E}(N) \to Y(N) \times \bbP^1` using the `3` distinct sections `(O, P, Q) \mapsto (0, 1, \infty)`. Coherent-sheaf fiber/algebra interpretability (`Lemma \ref{lem:coherent}`, `Lemma \ref{lem:families}`) uniformly interprets `\bbC(E_a)` over `\bbC(t)` and translation automorphisms `\sigma_P`, extracting `\bar{f}(P) = \sigma_P(f) - f \in E_b(\bbC)[N]`.

## Full TeX Source Audit (`sop.tex`, `483` lines)
- **Line 415 (`Lemma \ref{lem:coherent}` variable typo):** Writes `"polynomial functions on x"` instead of variety `"X"`.
- **Line 456 (`Lemma \ref{lem:families}` missing parentheses):** Writes `i^* f_* \mcO_Y(x)` instead of `(i^* f_* \mcO_Y)(x)` (cf. `line 438`), and `line 430` writes `x \in X` without `(k)` / `(\bbC)`.
- **Lines 430 & 457 (operator macro inconsistency):** Uses bare `Aut(Y)` and `\text{Aut}(Y)` even though `\Aut` was declared in the operator block (`line 132`).
- **Line 378 (deprecated font command):** Uses `\rm{Isog}` inside math mode instead of `\mathrm{Isog}`.
- **Line 464 vs 388 (`N > 2` vs `N >= 3`):** Section header introduces `N >= 3` (`line 388`) and proof writes `N > 2` (`line 464`).

## Verification Artifacts
- `verify_ct_strict_order_level_structure.py`: Pure-stdlib zero-float verifier (`python -W error`) running exact finite `p`-adic torsion quotient lattices `(Z / p^M Z)^2` (`p = 2, 3, 5`) confirming `<Q_i> \cap <P> = {0}`, `p | \deg(\pi_{i,j})`, prime divisibility impossibility of reverse marked isogenies, `[-1]`-orbit distinction for `O, P, Q` over `N = 3..12` (`line 466`), translation relation `\sigma_P(f) - f = \bar{f}(P)` (`line 472`), and finite-field matrix cokernels (`Lemma \ref{lem:coherent}`).
- `CtStrictOrderLevel.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
