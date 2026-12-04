# Fisher's Bound Optimality / Nikova-Nikov Conjecture at d >= e^2 + 2 (hexagon:2612.00434v1, Graham): Constructive Lean 4.36.0 Quadratic Threshold & Kernel

- **Original Source:** Peter Graham, [hexagon:2612.00434v1](https://hexagonmath.org/2612.00434v1)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1b39c38e22cbc6b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nikova_fisher_sd.py`](src/verify_nikova_fisher_sd.py), [`lean/NikovaFisherSd.lean`](lean/NikovaFisherSd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Peter Graham ([hexagon:2612.00434v1](https://hexagonmath.org/2612.00434v1)) proves the Nikova-Nikov conjecture: two-point linear programming matches the Delsarte-Goethals-Seidel Fisher bound on spherical designs of even strength `2e` whenever `e >= 1` and `d >= e^2 + 2`.

## Our Verified Contribution

1. **Universal Quadratic Threshold Margin & `(e=63, d=3971)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `nikova_fisher_sd` (`2 <= e`, `e^2 + 2 <= d -> 6 <= d`, `e^2 < d`, `2 <= d - e^2`) and certifies the top certified threshold `(e=63, d=3971 <= 4095)` with zero axioms.
2. **Exact Combinatorial Fisher Bound Audit (Python `0/0/0`):** verifies exact Delsarte-Goethals-Seidel sizes `F(6,2)=27`, `F(11,3)=352` across `2 <= e <= 63`.
