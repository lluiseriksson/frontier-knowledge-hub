# Mobile mmWave Beam Coherence Time & Inter-Path Differential Doppler: Constructive Lean 4 Universal Two-Path Gain Collapse 4*a1*a2, Universal Phase-Envelope Bracket & Zero-Axiom [] 49x Collapse Kernel

- **Original Paper:** Mohaned Chraiti, Ozgur Ercetin, Ali Ghrayeb, [arXiv:2612.03614](https://arxiv.org/abs/2612.03614)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05885d2d514ee70a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mmwave_differential_doppler.py`](src/verify_mmwave_differential_doppler.py), [`lean/MmwaveDifferentialDoppler.lean`](lean/MmwaveDifferentialDoppler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohaned Chraiti, Ozgur Ercetin, and Ali Ghrayeb ([arXiv:2612.03614](https://arxiv.org/abs/2612.03614), *Revisiting Beam Coherence Time for Mobile mmWave: Inter-Path Differential Doppler*) prove that inter-path differential Doppler degrades coherent beamforming gain even without angular misalignment.

## Our Verified Contribution

1. **Universal Two-Path Differential-Doppler Gain Collapse `(a1+a2)^2 - (a1-a2)^2 = 4*a1*a2 > 0`, Universal Phase-Envelope Bracket `D*(a1-a2)^2 <= D*(a1^2+a2^2) + 2*c*a1*a2 <= D*(a1+a2)^2` (`-D <= c <= D`) & Zero-Axiom `[]` `49x` Power-Collapse Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively severe gain loss purely from relative phase drift.
2. **Two-Path (`a1=4/5, a2=3/5`) Constructive-vs-Destructive `49x` Collapse & Equal-Path Nulling Audit (Python `0/0/0`):** certifies exact rational multipath power bounds.
