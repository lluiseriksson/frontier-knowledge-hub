# Beyond Fisher Information: Constructive Lean 4 Exact Integer-Polynomial Experiment Pair with Identical Fisher Information I(t) = 4 + 36 t^4 Everywhere Yet Opposite Global Identifiability

- **Original Paper:** Mojtaba Soltanalian, [arXiv:2612.02099](https://arxiv.org/abs/2612.02099)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e90ab2bbaef9cc48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_beyond_fisher_geometry.py`](src/verify_beyond_fisher_geometry.py), [`lean/BeyondFisherGeometry.lean`](lean/BeyondFisherGeometry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mojtaba Soltanalian ([arXiv:2612.02099](https://arxiv.org/abs/2612.02099), *Beyond Fisher Information: The Geometry of Computational Recoverability*) demonstrates that Gaussian experiments with identical Fisher information fields everywhere can exhibit starkly different global recoverability geometry.

## Our Verified Contribution

1. **Exact Integer-Polynomial Separation Witness `g_1(t) = (2t, 2t^3, 0, 0)` vs `g_2(t) = (2(t - t^3), 2t^2, t^2, t^2)` (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) **IDENTICAL LOCAL FISHER INFORMATION EVERYWHERE:** for EVERY `t : Int`, `‖g_1'(t)‖^2 = ‖g_2'(t)‖^2 = 4 + 36 t^4` identically; yet (b) **OPPOSITE GLOBAL IDENTIFIABILITY:** `g_1` satisfies `‖g_1(t_1) - g_1(t_2)‖^2 >= 4(t_1 - t_2)^2` (globally injective, `‖g_1(1) - g_1(-1)‖^2 = 32`), whereas `g_2(+1) = g_2(-1) = (0, 2, 1, 1)` (`‖g_2(1) - g_2(-1)‖^2 = 0`, complete global identifiability collapse!).
2. **1,062-Check Exact Polynomial Fisher & Chord-Distance Audit (Python `0/0/0`):** Audits 101 exact `I_1(t) = I_2(t) = 4 + 36 t^4` checks (`t = -50..50`), 961 global separation checks on `g_1`, and the `g_2(±1)` collision.
