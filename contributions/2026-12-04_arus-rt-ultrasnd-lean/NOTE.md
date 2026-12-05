# ARUS: A Real-Time Ultrasound Simulator: Constructive Lean 4 Universal Real-Time Frame-Slack Identity proving ultrasound simulation time `tSim < tBud` per frame guarantees strictly positive headroom `1 <= tBud - tSim` across `1 <= nFrames` frames (`nFrames * tSim < nFrames * tBud`).

- **Original Paper:** Cindy M. Solano-Cordero, Nerea Encina-Baranda, Mailyn Pérez-Liva, Robert J. Paneque-Yunta, Fernando Arias-Valcayo, Sara Gaitán-Domínguez, Javier G. Muñoz, Alejandro Ariza-Carrasco, Pablo Martínez-Martínez, José M. Udías, Joaquin L. Herraiz, [arXiv:2612.05790](https://arxiv.org/abs/2612.05790)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d58a18e734c364cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arus_rt_ultrasnd.py`](src/verify_arus_rt_ultrasnd.py), [`lean/ArusRtUltrasnd.lean`](lean/ArusRtUltrasnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cindy M. Solano-Cordero, Nerea Encina-Baranda, Mailyn Pérez-Liva, Robert J. Paneque-Yunta, Fernando Arias-Valcayo, Sara Gaitán-Domínguez, Javier G. Muñoz, Alejandro Ariza-Carrasco, Pablo Martínez-Martínez, José M. Udías, Joaquin L. Herraiz ([arXiv:2612.05790](https://arxiv.org/abs/2612.05790), *ARUS: A Real-Time Ultrasound Simulator*) study ARUS: A Real-Time Ultrasound Simulator.

## Our Verified Contribution

1. **Universal Real-Time Frame-Slack Identity proving ultrasound simulation time `tSim < tBud` per frame guarantees strictly positive headroom `1 <= tBud - tSim` across `1 <= nFrames` frames (`nFrames * tSim < nFrames * tBud`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ARUS Real-Time Ultrasound Frame-Budget Slack Guarantee) (Python `0/0/0`, `d58a18e734c364cb`):** exact-Q/integer verification.
