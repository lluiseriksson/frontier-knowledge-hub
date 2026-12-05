# Assessing Pressure Loading Strategies in Abdominal Aortic Aneurysms: CFD Hemodynamics versus Uniform Static Pressure: Constructive Lean 4 Universal Wall-Pressure Loading Contrast proving uniform static pressure `pUnif` and hemodynamic CFD wall pressure `pCfd` satisfy `min pUnif pCfd + Int.natAbs ((pCfd : Int) - (pUnif : Int)) = max pUnif pCfd`, coinciding iff pressure discrepancy vanishes.

- **Original Paper:** Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller, [arXiv:2612.05490](https://arxiv.org/abs/2612.05490)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b926a3067802ee19`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aaa_cfd_pload.py`](src/verify_aaa_cfd_pload.py), [`lean/AaaCfdPload.lean`](lean/AaaCfdPload.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller ([arXiv:2612.05490](https://arxiv.org/abs/2612.05490), *Assessing Pressure Loading Strategies in Abdominal Aortic Aneurysms: CFD Hemodynamics versus Uniform Static Pressure*) study Assessing Pressure Loading Strategies in Abdominal Aortic Aneurysms: CFD Hemodynamics versus Uniform Static Pressure.

## Our Verified Contribution

1. **Universal Wall-Pressure Loading Contrast proving uniform static pressure `pUnif` and hemodynamic CFD wall pressure `pCfd` satisfy `min pUnif pCfd + Int.natAbs ((pCfd : Int) - (pUnif : Int)) = max pUnif pCfd`, coinciding iff pressure discrepancy vanishes. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Abdominal Aortic Aneurysm CFD vs Uniform Pressure Spread Identity) (Python `0/0/0`, `b926a3067802ee19`):** exact-Q/integer verification.
