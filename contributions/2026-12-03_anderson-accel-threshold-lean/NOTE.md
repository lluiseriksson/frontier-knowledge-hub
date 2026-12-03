# Global Convergence of Anderson Acceleration: Constructive Lean 4 Universal Algebraic Certification of Sharp AA(1) Threshold q_c = (3 + 2*sqrt(5))/11 (11*P(q) = (11*q - 3)^2 - 20), Contraction Uniqueness & Zero-Axiom [] [0.679, 0.680] Bracket Kernel

- **Original Paper:** Thanin Quartz, Jun Liu, Hans De Sterck, [arXiv:2612.02735](https://arxiv.org/abs/2612.02735)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11a8be52fcac0224`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_anderson_accel_threshold.py`](src/verify_anderson_accel_threshold.py), [`lean/AndersonAccelThreshold.lean`](lean/AndersonAccelThreshold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thanin Quartz, Jun Liu, and Hans De Sterck ([arXiv:2612.02735](https://arxiv.org/abs/2612.02735), *On the Global Convergence of Anderson Acceleration*) prove that AA(1) converges globally for every q-Lipschitz map with q < q_c = (3 + 2*sqrt(5))/11, while AA(m) for m >= 2 can diverge exponentially for any q in (0, 1).

## Our Verified Contribution

1. **Universal Algebraic Identity for the Sharp AA(1) Threshold (`11*(11*p^2 - 6*p*D - D^2) = (11*p - 3*D)^2 - 20*D^2`), Universal Contractive Fixed-Point Uniqueness & Zero-Axiom `[]` `[679/1000, 680/1000]` Tight Rational Bracket Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact rational membership `q < q_c` with zero floating-point arithmetic.
2. **Exact-Q Minimal Polynomial `11*q^2 - 6*q - 1` Bracket Audit (Python `0/0/0`):** confirms `P(679/1000) < 0 < P(680/1000)`.
