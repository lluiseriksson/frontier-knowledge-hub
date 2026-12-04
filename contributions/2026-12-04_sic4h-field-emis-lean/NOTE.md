# Experimental validation of 4H-SiC as a high-power field emission material: Constructive Lean 4 Universal emitter power-handling scaling proving sustaining higher anode bias (`v1 < v2`) at positive emission current `1 <= I` strictly elevates delivered power (`I * v1 < I * v2`)

- **Original Paper:** Salvador Barranco Cárceles, Anthony Ayari, Pascal Vincent, Elias Aguili, Peter Lomax, Aquila Mavalankar, [arXiv:2612.00216](https://arxiv.org/abs/2612.00216)
- **Date (UTC):** 2026-12-04T07:17:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7376bf1681742213`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sic4h_field_emis.py`](src/verify_sic4h_field_emis.py), [`lean/Sic4hFieldEmis.lean`](lean/Sic4hFieldEmis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Salvador Barranco Cárceles, Anthony Ayari, Pascal Vincent, Elias Aguili, Peter Lomax, Aquila Mavalankar ([arXiv:2612.00216](https://arxiv.org/abs/2612.00216), *Experimental validation of 4H-SiC as a high-power field emission material*) study Experimental validation of 4H-SiC as a high-power field emission material.

## Our Verified Contribution

1. **Universal emitter power-handling scaling proving sustaining higher anode bias (`v1 < v2`) at positive emission current `1 <= I` strictly elevates delivered power (`I * v1 < I * v2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (4H-SiC High-Power Field-Emission Voltage-Power Monotonicity) (Python `0/0/0`, `7376bf1681742213`):** exact-Q/integer verification.
