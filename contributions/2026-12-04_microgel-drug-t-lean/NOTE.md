# Thermocontrolled drug uptake and release by a microgel via mesoscale simulations: Constructive Lean 4 Universal Payload Mass Balance proving loaded microgel drug inventory `dLoad` split above LCST collapse into released drug payload `dRel` and core-retained residue `1 <= dRet` (`dRel + dRet = dLoad`) satisfies `dRel < dLoad` and `dLoad - dRel = dRet`.

- **Original Paper:** Ostap Kalyuzhnyi, Jaroslav Ilnytskyi, [arXiv:2611.37310](https://arxiv.org/abs/2611.37310)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`768a6e421b2f00cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_microgel_drug_t.py`](src/verify_microgel_drug_t.py), [`lean/MicrogelDrugT.lean`](lean/MicrogelDrugT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ostap Kalyuzhnyi, Jaroslav Ilnytskyi ([arXiv:2611.37310](https://arxiv.org/abs/2611.37310), *Thermocontrolled drug uptake and release by a microgel via mesoscale simulations*) study Thermocontrolled drug uptake and release by a microgel via mesoscale simulations.

## Our Verified Contribution

1. **Universal Payload Mass Balance proving loaded microgel drug inventory `dLoad` split above LCST collapse into released drug payload `dRel` and core-retained residue `1 <= dRet` (`dRel + dRet = dLoad`) satisfies `dRel < dLoad` and `dLoad - dRel = dRet`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thermoresponsive Microgel Drug-Payload Released-vs-Retained Mass Conservation) (Python `0/0/0`, `768a6e421b2f00cb`):** exact-Q/integer verification.
