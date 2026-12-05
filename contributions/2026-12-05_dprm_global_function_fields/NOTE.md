# Cycle #526: Diophantine Sets & DPRM Over Global Function Fields (`arXiv:2611.31218`)

- **Paper:** Hector Pasten & Xavier Vidaux, *Diophantine sets over global function fields* ([arXiv:2611.31218](https://arxiv.org/abs/2611.31218), `math.NT`)
- **Source Audited:** `papers/2611_31218/DPRMff261123-1.tex` (`705` lines, full read)

## Key Mathematical Contributions
1. **`Theorem A` (`k[t]` Diophantine in `F = k(t)` for `q \equiv 3 \pmod 4`):** Defines `\Xi(x)` via the Frobenius power relation `\Fcal`, Demeyer's degree-`RE` encoding (`Lemma \ref{LemmaDegrees}`), and the Pheidas predicate `\Phi` to isolate polynomials `k[t] \setminus F^p` inside `F`.
2. **`Theorem B` (`F` Diophantine in Global Function Field `K/F`):** Combines `Psi(x)`, Frobenius `\Pcal`/`\Fcal`, Mason–Stothers (`Lemma \ref{LemmaMason}`), and Chebotarev density (`Lemma \ref{LemmaChebotarev}`) over the Galois closure `L/K`, forcing any `K`-solution of `Psi` into the Frobenius fixed field `F k_L \cap K = F`.
3. **`Theorem C` (DPRM Property Over `K`):** Combines `Thm A`, `Thm B`, and Demeyer (2007) to show Diophantine sets in `K^n` coincide with listable sets.
4. **Two-Quartic / 2-Isogeny Descent Construction of `\Theta(b)` (`Sec \ref{SecElliptic}`):** Uses elliptic curves `E_D: y^2 = x^3 - Dx` and `E'_D: y^2 = x^3 + 4Dx`, Cassels–Tate pairing square-order elimination (`Lemma \ref{LemmaRational}`), local Selmer orthogonality (`EqnLocTable`), and Dirichlet character twists (`EqnTwist`) to construct rational points solving `\Theta(b)`.

## Full TeX Source Audit (`DPRMff261123-1.tex`, `705` lines)
- **Line 492 (`q = 3, g = 0` lower-bound edge case in `Thm A`):** `Proof of Thm A` requires `s` divisible by every positive integer up to `q^{s_1} + c_1`, inheriting `c_1 = 2c_\Phi + (4g - 4)/n` from `Lemma \ref{LemmaHeight}`. When `K = \F_3(t)` (`g = 0, n = 1`) and `S_\Phi = \emptyset, s_1 = 1`, `q^{s_1} + c_1 = 3 - 4 = -1 < 0`, yielding an empty threshold without taking `\max(q^{s_1} + c_1, 1)` or `s_1 \ge 2`.
- **Line 477 (undefined notation `A`):** Writes `z \in A \setminus \{0\}` where `A` is never introduced (authors mean `k[t]`).
- **Line 320 (punctuation):** Missing period at end of `Proposition \ref{PropTheta}`.
- **Lines 17–25 (duplicate package imports):** Loads `amsmath`, `amssymb`, `amsthm`, `graphicx` twice (`lines 8–16` and `20–25`).
- **Lines 645–675 (bibliography formatting):** Incomplete punctuation/arXiv fields on `OpenAI` (`line 674`), `Glazer` (`line 660`), `BhargavaBurungale`/`Burungale` (`lines 645–648`).

## Verification Artifacts
- `verify_dprm_global_function_fields.py`: Pure-stdlib zero-float verifier (`python -W error`) implementing exact `\F_q[t]` polynomial ring arithmetic (`q = 3, 7, 11`), exhaustive `\F_q` quadratic non-residue `-1` checks, exact symbolic/numeric verification of both quartic substitutions `(\nu, \mu), (\nu', \mu')` for `\Theta(b)`, valuation parity contradiction (`Lemma 2.1`), Frobenius `\Pcal`/`\Fcal` power synchronization (`Lemma \ref{LemmaFrob}`), `Lemma \ref{LemmaPolys}` finite-field splitting checks, local Selmer table orthogonality `|W_v| |W'_v| = 4`, and the `line 492` `g = 0, q = 3` edge-case check.
- `DprmGlobalFunctionFields.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
