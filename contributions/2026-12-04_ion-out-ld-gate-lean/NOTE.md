# An Out-of-Lamb-Dicke Optimization Scheme for Multi-Level Trapped-Ion Gates: Constructive Lean 4 Universal Gate-Infidelity Drop proving higher optimized gate fidelity `fLD < fOpt <= scale` strictly reduces infidelity `scale - fOpt < scale - fLD` by exact improvement `(scale - fOpt) + (fOpt - fLD) = scale - fLD`.

- **Original Paper:** Agustin Valdes Martinez, Kyle DeBry, Alexandra Plocki, Robert McConnell, Colin D. Bruzewicz, John Chiaverini, Isaac L. Chuang, [arXiv:2612.06039](https://arxiv.org/abs/2612.06039)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1a6a8d9f5fb8495`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ion_out_ld_gate.py`](src/verify_ion_out_ld_gate.py), [`lean/IonOutLdGate.lean`](lean/IonOutLdGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Agustin Valdes Martinez, Kyle DeBry, Alexandra Plocki, Robert McConnell, Colin D. Bruzewicz, John Chiaverini, Isaac L. Chuang ([arXiv:2612.06039](https://arxiv.org/abs/2612.06039), *An Out-of-Lamb-Dicke Optimization Scheme for Multi-Level Trapped-Ion Gates*) study An Out-of-Lamb-Dicke Optimization Scheme for Multi-Level Trapped-Ion Gates.

## Our Verified Contribution

1. **Universal Gate-Infidelity Drop proving higher optimized gate fidelity `fLD < fOpt <= scale` strictly reduces infidelity `scale - fOpt < scale - fLD` by exact improvement `(scale - fOpt) + (fOpt - fLD) = scale - fLD`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Out-of-Lamb-Dicke Trapped-Ion Gate Infidelity Reduction Identity) (Python `0/0/0`, `b1a6a8d9f5fb8495`):** exact-Q/integer verification.
