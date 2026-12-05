# Sweep #6173 — Assessing Pressure Loading Strategies in Abdominal Aortic Aneurysms: CFD Hemodynamics versus Uniform Static Pressure: Constructive Lean 4 Universal Wall-Pressure Loading Contrast proving uniform static pressure `pUnif` and hemodynamic CFD wall pressure `pCfd` satisfy `min pUnif pCfd + Int.natAbs ((pCfd : Int) - (pUnif : Int)) = max pUnif pCfd`, coinciding iff pressure discrepancy vanishes. (`arXiv:2612.05490`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller ([arXiv:2612.05490](https://arxiv.org/abs/2612.05490))
- **Contribution:** `contributions/2026-12-04_aaa-cfd-pload-lean` (#5960)
- **Verification:** Python `0/0/0` (`b926a3067802ee19`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Wall-Pressure Loading Contrast proving uniform static pressure `pUnif` and hemodynamic CFD wall pressure `pCfd` satisfy `min pUnif pCfd + Int.natAbs ((pCfd : Int) - (pUnif : Int)) = max pUnif pCfd`, coinciding iff pressure discrepancy vanishes. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Abdominal Aortic Aneurysm CFD vs Uniform Pressure Spread Identity) (`0/0/0`):** exact arithmetic audit (`b926a3067802ee19`).
