# Cycle #1362 — Pythagoras Numbers of Biquadratic Forms

- **Source:** [arXiv:2612.06574](https://arxiv.org/abs/2612.06574) (`math.AG` / `math.OC`)
- **Authors:** Grigoriy Blekherman, Alex Dunbar, Keru Zhou
- **Scope:** Exact rational (`fractions.Fraction`, zero float) verification of Theorem `thm:IntroTheoremX2n` ($\mathrm{py}(X_{2,n}) = 2n+2$, extreme-ray Hankel bound $\binom{1+r}{2} \le 1 + 3\binom{n+1}{2}$), Proposition `prop:DimBoundsPy`, Theorem `thm:IntroThmQP` ($\mathrm{qp}(X_{m,n}) \le 3 + mn - (m+n)$ vs. $2(m+n-1)$), and exact Plücker-syzygy Gram rank compression ($4 \to 3$) on $X_{1,1}$, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_biquadratic_pythagoras_numbers.py`](verify_biquadratic_pythagoras_numbers.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`BiquadraticPythagorasNumbers.lean`](lean/BiquadraticPythagorasNumbers.lean)
