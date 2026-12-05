# Sweep #6427 — Longitudinal spin transfer $D_{\rm LL}$ in $\vec{p}\,p\to\vecΛX$ at next-to-leading order in QCD: Constructive Lean 4 Universal Helicity-Aligned Spin Transfer proving same-helicity and opposite-helicity cross sections `(sPar, sAnt)` obey `min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt`, with zero longitudinal spin transfer (`D_LL = 0`) iff `sPar = sAnt`. (`arXiv:2612.05480`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Barbara Jäger, Zhong-Bo Kang, Marco Stratmann, Werner Vogelsang, Fabian Wunder, Congyue Zhang ([arXiv:2612.05480](https://arxiv.org/abs/2612.05480))
- **Contribution:** `contributions/2026-12-04_pp-lam-dll-nlo-lean` (#6214)
- **Verification:** Python `0/0/0` (`0cab7673acadef49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Helicity-Aligned Spin Transfer proving same-helicity and opposite-helicity cross sections `(sPar, sAnt)` obey `min sPar sAnt + Int.natAbs ((sPar : Int) - (sAnt : Int)) = max sPar sAnt`, with zero longitudinal spin transfer (`D_LL = 0`) iff `sPar = sAnt`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NLO QCD Polarized pp -> Lambda X Longitudinal Spin-Transfer Identity) (`0/0/0`):** exact arithmetic audit (`0cab7673acadef49`).
