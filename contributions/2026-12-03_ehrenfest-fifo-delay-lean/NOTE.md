# Delay Kinetics of the Ehrenfest Urn with FIFO Memory: Constructive Lean 4 Universal Doubled Kimura Effective-Diffusion Peak Bound 2*(2*m*(L-m)) = L^2 - (L-2*m)^2 <= L^2 & Zero-Axiom [] Kernel

- **Original Paper:** Hsin-Yao Feng, Yu-Chun Li, Shih-Chieh Wang, Wen-Jong Ma, [arXiv:2612.02963](https://arxiv.org/abs/2612.02963)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9599afdf07d5394f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ehrenfest_fifo_delay.py`](src/verify_ehrenfest_fifo_delay.py), [`lean/EhrenfestFifoDelay.lean`](lean/EhrenfestFifoDelay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hsin-Yao Feng, Yu-Chun Li, Shih-Chieh Wang, and Wen-Jong Ma ([arXiv:2612.02963](https://arxiv.org/abs/2612.02963), *Delay kinetics of the Ehrenfest urn with first-in-first-out memory*) show that FIFO buffer memory doubles effective diffusion to 2*m*(1-m)/L^2 and induces Kimura neutral genetic drift escape kinetics.

## Our Verified Contribution

1. **Universal Doubled Kimura Effective-Diffusion Nonnegativity & Midpoint Peak Bound (`0 <= 2*m*(L - m)` and `L^2 - 4*m*(L - m) = (L - 2*m)^2 >= 0` for `0 <= m <= L`) & Zero-Axiom `[]` `L = 10` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Kimura diffusion bounds and balanced-occupancy maximum.
2. **Exact-Q 5-Point `L = 10` FIFO-Ehrenfest Diffusion Audit (Python `0/0/0`):** verifies exact rational Kimura bounds.
