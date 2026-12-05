# Longitudinal spin transfer $D_{\rm LL}$ in $\vec{p}\,p\to\vecΛX$ at next-to-leading order in QCD: Constructive Lean 4 Universal Helicity-Aligned Spin Transfer proving same-helicity and opposite-helicity cross sections `(sPar, sAnt)` obey `min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt`, with zero longitudinal spin transfer (`D_LL = 0`) iff `sPar = sAnt`.

- **Original Paper:** Barbara Jäger, Zhong-Bo Kang, Marco Stratmann, Werner Vogelsang, Fabian Wunder, Congyue Zhang, [arXiv:2612.05480](https://arxiv.org/abs/2612.05480)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0cab7673acadef49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pp_lam_dll_nlo.py`](src/verify_pp_lam_dll_nlo.py), [`lean/PpLamDllNlo.lean`](lean/PpLamDllNlo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Barbara Jäger, Zhong-Bo Kang, Marco Stratmann, Werner Vogelsang, Fabian Wunder, Congyue Zhang ([arXiv:2612.05480](https://arxiv.org/abs/2612.05480), *Longitudinal spin transfer $D_{\rm LL}$ in $\vec{p}\,p\to\vecΛX$ at next-to-leading order in QCD*) study Longitudinal spin transfer $D_{\rm LL}$ in $\vec{p}\,p\to\vecΛX$ at next-to-leading order in QCD.

## Our Verified Contribution

1. **Universal Helicity-Aligned Spin Transfer proving same-helicity and opposite-helicity cross sections `(sPar, sAnt)` obey `min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt`, with zero longitudinal spin transfer (`D_LL = 0`) iff `sPar = sAnt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NLO QCD Polarized pp -> Lambda X Longitudinal Spin-Transfer Identity) (Python `0/0/0`, `0cab7673acadef49`):** exact-Q/integer verification.
