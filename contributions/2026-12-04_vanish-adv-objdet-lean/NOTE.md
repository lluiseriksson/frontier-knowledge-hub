# Feature Suppression for Black-Box Vanishing Adversarial Attack in Object Detection: Constructive Lean 4 Universal vanishing-attack effectiveness proving post-suppression detections strictly below clean detections (`nPost < nPre`) certify positive vanished-object count (`1 <= nPre - nPost`) with exact recovery

- **Original Paper:** Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison, [arXiv:2612.02148](https://arxiv.org/abs/2612.02148)
- **Date (UTC):** 2026-12-04T09:44:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d180f4e7e968a23b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vanish_adv_objdet.py`](src/verify_vanish_adv_objdet.py), [`lean/VanishAdvObjdet.lean`](lean/VanishAdvObjdet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison ([arXiv:2612.02148](https://arxiv.org/abs/2612.02148), *Feature Suppression for Black-Box Vanishing Adversarial Attack in Object Detection*) study Feature Suppression for Black-Box Vanishing Adversarial Attack in Object Detection.

## Our Verified Contribution

1. **Universal vanishing-attack effectiveness proving post-suppression detections strictly below clean detections (`nPost < nPre`) certify positive vanished-object count (`1 <= nPre - nPost`) with exact recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Black-Box Vanishing Adversarial-Attack Object-Suppression Witness) (Python `0/0/0`, `d180f4e7e968a23b`):** exact-Q/integer verification.
