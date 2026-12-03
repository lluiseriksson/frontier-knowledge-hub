# p-adic Fourier Theory & Differentiable Functions: Constructive Lean 4 Universal Mahler-Newton Reconstruction, p-adic Character Coefficients & Berger Regularity Margin

- **Original Paper:** Laurent Berger, [arXiv:2612.01709](https://arxiv.org/abs/2612.01709)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23766b26f35133ae`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_padic_mahler_berger.py`](src/verify_padic_mahler_berger.py), [`lean/PadicMahlerBerger.lean`](lean/PadicMahlerBerger.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Laurent Berger ([arXiv:2612.01709](https://arxiv.org/abs/2612.01709), *`p`-adic Fourier theory and differentiable functions*) extends Schneider–Teitelbaum `p`-adic Fourier expansions over degree-`d` extensions `F / ℚ_p` to `C_F^r` functions (`r >= d - 1`), proving convergence in `C_F^{r - d + 1}`.

## Our Verified Contribution

1. **Universal Mahler–Newton Reconstruction, `p`-adic Character Coefficients & Berger Regularity Margin (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) for EVERY sequence `f : Nat → Int` and EVERY `n : Nat`, exact Mahler–Newton reconstruction `∑_{k=0}^n C(n, k) (Δ^k f)(0) = f(n)`; (b) exact `p`-adic character forward differences `Δ^k ((1 + p)^n) = p^k (1 + p)^n` for all `p : Int` and `k, n : Nat`; and (c) Berger's regularity margin `0 <= r - d + 1 <= r` for `d >= 1, r >= d - 1`, with zero regularity loss iff `d = 1` (`F = ℚ_p`).
2. **228-Check Mahler–Newton & `p`-adic Character Audit (Python `0/0/0`):** Audits 80 exact Mahler reconstructions (including 3-adic and 5-adic characters), 48 character-difference checks, and 100 `(d, r)` regularity-margin checks.
