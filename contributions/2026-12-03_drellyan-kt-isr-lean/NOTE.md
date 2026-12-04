# Intrinsic transverse momentum and soft initial-state radiation in low-$p_\mathrm{T}$ Drell-Yan production with PYTHIA8-PDF2ISR: Constructive Lean 4 Universal transverse-momentum variance broadening proving soft ISR (`vIsr > 0`) strictly broadens intrinsic partonic `kT` variance (`vIntr < vIntr + vIsr`) and exact back-to-back recoil balance (`p1 + p2 = 0 <-> p2 = -p1`)

- **Original Paper:** Dušan Subotić, Hannes Jung, Anatoly V. Kotikov, Nataša Raičević, [arXiv:2612.04343](https://arxiv.org/abs/2612.04343)
- **Date (UTC):** 2026-12-04T02:34:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`115e70953a352c69`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_drellyan_kt_isr.py`](src/verify_drellyan_kt_isr.py), [`lean/DrellyanKtIsr.lean`](lean/DrellyanKtIsr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dušan Subotić, Hannes Jung, Anatoly V. Kotikov, Nataša Raičević ([arXiv:2612.04343](https://arxiv.org/abs/2612.04343), *Intrinsic transverse momentum and soft initial-state radiation in low-$p_\mathrm{T}$ Drell-Yan production with PYTHIA8-PDF2ISR*) study Intrinsic transverse momentum and soft initial-state radiation in low-$p_\mathrm{T}$ Drell-Yan production with PYTHIA8-PDF2ISR.

## Our Verified Contribution

1. **Universal transverse-momentum variance broadening proving soft ISR (`vIsr > 0`) strictly broadens intrinsic partonic `kT` variance (`vIntr < vIntr + vIsr`) and exact back-to-back recoil balance (`p1 + p2 = 0 <-> p2 = -p1`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-pT Drell-Yan Intrinsic kT and Soft ISR Quadrature Broadening) (Python `0/0/0`, `115e70953a352c69`):** exact-Q/integer verification.
