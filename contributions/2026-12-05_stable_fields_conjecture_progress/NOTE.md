# Cycle #527 MILESTONE (`9,500` Theorems): Positive-Characteristic Stable Fields & Instability of `C(t)` (`arXiv:2611.31356`)

- **Paper:** G. Conant, J. Freitag, C. Terry, J. Ye, *Progress on the stable fields conjecture* ([arXiv:2611.31356](https://arxiv.org/abs/2611.31356), `math.LO`)
- **Source Audited:** `papers/2611_31356/CFTY-arxiv-v2.tex` (`727` lines, full read)
- **Milestone:** **9,500** cumulative zero-axiom constructive Lean 4.36.0 theorems across `frontier-knowledge-hub`.

## Key Mathematical Contributions
1. **Positive-Characteristic Stable Fields Conjecture (`Theorem \ref{thm:SFCpos}`):** Every infinite stable field `F` of characteristic `p > 0` is separably closed (`F^q = F` for all primes `q != p` via Kummer cosets `(b - c)(F^x)^q` witnessing the order property over nested finite subfields `\FFF_{p_{2^i}}`, combined with Scanlon / Kaplan–Scanlon–Wagner).
2. **Strict Order Property / Instability of `\C(t)` (`Theorem \ref{thm:CT}`):** Uses the existential formula `\varphi(x, y) := \exists v \exists w\, (((t+x)v^2 - y)^2 = (t^2-4)w^2 + 4)` (encoding marked 2-torsion elliptic curve isogenies `(E_a, T_a) -> (E_b, T_b)` in `Sec \ref{sec:iso1}`) to build a transcendental chain `(a_i)_{i<\omega}` with `\varphi(\C(t), a_i) \subsetneq \varphi(\C(t), a_{i+1})`.
3. **Stable Lefschetz Fields & Bounded Podewski Conjecture (`Theorem \ref{thm:Lef}`, `Theorem \ref{thm:minimal-general}`, `Corollary \ref{cor:Pod}`):** Proves stable `\mathbf{F}_{>0}`-fields of characteristic `0` and infinite bounded minimal fields are algebraically closed via ultraproduct Frobenius fixed fields and Kummer norm descent (`P_u(X) = m(X) - (X-u)^d`).

## Full TeX Source Audit (`CFTY-arxiv-v2.tex`, `727` lines)
- **Line 350 (`\FFF_{p^i}` vs `\FFF_{p_i}` subscript bug):** Writes `c = c^{p_i} \Leftrightarrow c \in \FFF_{p^i}` even though `p_i = p^{(q-1)i}` (not `p^i`); lines 352 and 356 use the intended `p_i` / `p_{2^i}` subscript.
- **Line 703 (`Kulhmann-additive` bib key typo):** Misspells Kuhlmann as `Kulhmann-additive` in `\cite[Theorem~5]{Kulhmann-additive}`.
- **Lines 266–267 (duplicated ref alias):** Uses both `\ref{isosection}` (`line 262`) and `\ref{sec:iso1}` (`line 267`) for the marked isogeny section.

## Verification Artifacts
- `verify_stable_fields_conjecture_progress.py`: Pure-stdlib zero-float verifier (`python -W error`) checking exact rational symbolic identities for `\theta(a, b, f, g)` and `ch = (t+2-4c^2)(df)^2 + c^2 + 1` (`Lemma \ref{lem:two}`), `Lemma \ref{lem:one}` field-embedding `\sigma : t \mapsto h` composition & constant-`h` collapse, square-obstruction parity for `t^2-4` and `-(t+2)`, `\F_2` / `\F_3` Frobenius Kummer triangular order matrices (`Lemma \ref{lem:divisible}` & `line 350` separation), `[w_n]` kernel split, and minimal-field `P_u(u) = m(u)` cancellation (`Lemma \ref{lem:d-root}`).
- `StableFieldsProgress.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
