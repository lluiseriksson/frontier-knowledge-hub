# HeRDA: Healthy-Reference Domain Adaptation for Plant Disease Diagnosis: Constructive Lean 4 Universal domain-shift cancellation proving differencing a diseased plant feature against an in-domain healthy reference cancels any shared additive domain shift `s` (`(xDis + s) - (xHlth + s) = xDis - xHlth`)

- **Original Paper:** Tatsuki Azegami, Takuro Kawada, Yuji Arima, Hitoshi Iyatomi, [arXiv:2612.01158](https://arxiv.org/abs/2612.01158)
- **Date (UTC):** 2026-12-04T09:45:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e1329a735d7e2df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_herda_plant_ref.py`](src/verify_herda_plant_ref.py), [`lean/HerdaPlantRef.lean`](lean/HerdaPlantRef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tatsuki Azegami, Takuro Kawada, Yuji Arima, Hitoshi Iyatomi ([arXiv:2612.01158](https://arxiv.org/abs/2612.01158), *HeRDA: Healthy-Reference Domain Adaptation for Plant Disease Diagnosis*) study HeRDA: Healthy-Reference Domain Adaptation for Plant Disease Diagnosis.

## Our Verified Contribution

1. **Universal domain-shift cancellation proving differencing a diseased plant feature against an in-domain healthy reference cancels any shared additive domain shift `s` (`(xDis + s) - (xHlth + s) = xDis - xHlth`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HeRDA Healthy-Reference Domain-Shift Cancellation Identity) (Python `0/0/0`, `4e1329a735d7e2df`):** exact-Q/integer verification.
