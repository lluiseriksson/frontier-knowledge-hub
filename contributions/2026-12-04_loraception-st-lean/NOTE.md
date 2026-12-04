# LoRAception: Predicting and Composing LoRAs for Content-Preserving Style Transfer: Constructive Lean 4 Universal Composed-LoRA Rank Envelope proving content and style adapter ranks `rCont <= rMax` and `rStyle <= rMax` bound merged rank `rCont + rStyle <= 2 * rMax`

- **Original Paper:** Oğuz Kağan Hitit, Hakan Çapuk, İdil Görgülü, Damla Görgülü, Erkut Erdem, Aykut Erdem, [arXiv:2612.04654](https://arxiv.org/abs/2612.04654)
- **Date (UTC):** 2026-12-04T18:58:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cbab39db1452174a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loraception_st.py`](src/verify_loraception_st.py), [`lean/LoraceptionSt.lean`](lean/LoraceptionSt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oğuz Kağan Hitit, Hakan Çapuk, İdil Görgülü, Damla Görgülü, Erkut Erdem, Aykut Erdem ([arXiv:2612.04654](https://arxiv.org/abs/2612.04654), *LoRAception: Predicting and Composing LoRAs for Content-Preserving Style Transfer*) study LoRAception: Predicting and Composing LoRAs for Content-Preserving Style Transfer.

## Our Verified Contribution

1. **Universal Composed-LoRA Rank Envelope proving content and style adapter ranks `rCont <= rMax` and `rStyle <= rMax` bound merged rank `rCont + rStyle <= 2 * rMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoRAception Content-Style Adapter Composition Rank Envelope) (Python `0/0/0`, `cbab39db1452174a`):** exact-Q/integer verification.
