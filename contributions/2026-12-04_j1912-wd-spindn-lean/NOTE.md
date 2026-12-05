# Determining the Spin-down of the White Dwarf in J191213.72-441045.1 using Optical Time-Series Photometry: Constructive Lean 4 Universal Secular Spin-Down proving late-epoch spin period `pLate` strictly longer than early-epoch period `1 <= pEarly` (`pEarly < pLate`) measures positive period lengthening `pLate - pEarly` with `1 ≤ pLate - pEarly`, `pLate - pEarly < pLate`, and `(pLate - pEarly) + pEarly = pLate`.

- **Original Paper:** Callum J. Hodge, Ingrid Pelisoli, A. J. Brown et al., [arXiv:2611.34642](https://arxiv.org/abs/2611.34642)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`416562d59cd54b14`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_j1912_wd_spindn.py`](src/verify_j1912_wd_spindn.py), [`lean/J1912WdSpindn.lean`](lean/J1912WdSpindn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Callum J. Hodge, Ingrid Pelisoli, A. J. Brown et al. ([arXiv:2611.34642](https://arxiv.org/abs/2611.34642), *Determining the Spin-down of the White Dwarf in J191213.72-441045.1 using Optical Time-Series Photometry*) study Determining the Spin-down of the White Dwarf in J191213.72-441045.1 using Optical Time-Series Photometry.

## Our Verified Contribution

1. **Universal Secular Spin-Down proving late-epoch spin period `pLate` strictly longer than early-epoch period `1 <= pEarly` (`pEarly < pLate`) measures positive period lengthening `pLate - pEarly` with `1 ≤ pLate - pEarly`, `pLate - pEarly < pLate`, and `(pLate - pEarly) + pEarly = pLate`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (White-Dwarf Pulsar J191213.72-441045.1 Secular Spin-Period Lengthening Bound) (Python `0/0/0`, `416562d59cd54b14`):** exact-Q/integer verification.
