# Sweep #6187 — ARUS: A Real-Time Ultrasound Simulator: Constructive Lean 4 Universal Real-Time Frame-Slack Identity proving ultrasound simulation time `tSim < tBud` per frame guarantees strictly positive headroom `1 <= tBud - tSim` across `1 <= nFrames` frames (`nFrames * tSim < nFrames * tBud`). (`arXiv:2612.05790`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Cindy M. Solano-Cordero, Nerea Encina-Baranda, Mailyn Pérez-Liva, Robert J. Paneque-Yunta, Fernando Arias-Valcayo, Sara Gaitán-Domínguez, Javier G. Muñoz, Alejandro Ariza-Carrasco, Pablo Martínez-Martínez, José M. Udías, Joaquin L. Herraiz ([arXiv:2612.05790](https://arxiv.org/abs/2612.05790))
- **Contribution:** `contributions/2026-12-04_arus-rt-ultrasnd-lean` (#5974)
- **Verification:** Python `0/0/0` (`d58a18e734c364cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Real-Time Frame-Slack Identity proving ultrasound simulation time `tSim < tBud` per frame guarantees strictly positive headroom `1 <= tBud - tSim` across `1 <= nFrames` frames (`nFrames * tSim < nFrames * tBud`). (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ARUS Real-Time Ultrasound Frame-Budget Slack Guarantee) (`0/0/0`):** exact arithmetic audit (`d58a18e734c364cb`).
