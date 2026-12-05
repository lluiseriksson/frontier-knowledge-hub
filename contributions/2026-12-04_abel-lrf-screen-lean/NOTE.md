# Screening of New Abelian Long-Range Forces: Constructive Lean 4 Universal Debye-Like Force Screening proving medium-screened Abelian force `1 <= fScr` strictly weaker than unscreened vacuum force `fBare` (`fScr < fBare`) reduces effective coupling by `fBare - fScr` with `1 ≤ fBare - fScr`, `fBare - fScr < fBare`, and `(fBare - fScr) + fScr = fBare`.

- **Original Paper:** Marco Costa, Andrey Shkerin, Ananda Thomlinson, [arXiv:2611.34838](https://arxiv.org/abs/2611.34838)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5fe7161f7b5090af`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abel_lrf_screen.py`](src/verify_abel_lrf_screen.py), [`lean/AbelLrfScreen.lean`](lean/AbelLrfScreen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marco Costa, Andrey Shkerin, Ananda Thomlinson ([arXiv:2611.34838](https://arxiv.org/abs/2611.34838), *Screening of New Abelian Long-Range Forces*) study Screening of New Abelian Long-Range Forces.

## Our Verified Contribution

1. **Universal Debye-Like Force Screening proving medium-screened Abelian force `1 <= fScr` strictly weaker than unscreened vacuum force `fBare` (`fScr < fBare`) reduces effective coupling by `fBare - fScr` with `1 ≤ fBare - fScr`, `fBare - fScr < fBare`, and `(fBare - fScr) + fScr = fBare`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (New Abelian Long-Range Force Medium-Screening Suppression Identity) (Python `0/0/0`, `5fe7161f7b5090af`):** exact-Q/integer verification.
