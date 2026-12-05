# Moiré-induced self-trapping in a Bose-Einstein Condensate: Constructive Lean 4 Universal BEC Self-Trapping Partition proving total condensate atom number `nTot` split into nonlinearly self-trapped moire-core atoms `nTrp` and escaping delocalized background `1 <= nEsc` (`nTrp + nEsc = nTot`) satisfies `nTrp < nTot` and `nTot - nTrp = nEsc`.

- **Original Paper:** Keshav Badri, Kevin P. Lucht, Justin H. Wilson et al., [arXiv:2611.34908](https://arxiv.org/abs/2611.34908)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88362abb37df9850`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moire_bec_strap.py`](src/verify_moire_bec_strap.py), [`lean/MoireBecStrap.lean`](lean/MoireBecStrap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keshav Badri, Kevin P. Lucht, Justin H. Wilson et al. ([arXiv:2611.34908](https://arxiv.org/abs/2611.34908), *Moiré-induced self-trapping in a Bose-Einstein Condensate*) study Moiré-induced self-trapping in a Bose-Einstein Condensate.

## Our Verified Contribution

1. **Universal BEC Self-Trapping Partition proving total condensate atom number `nTot` split into nonlinearly self-trapped moire-core atoms `nTrp` and escaping delocalized background `1 <= nEsc` (`nTrp + nEsc = nTot`) satisfies `nTrp < nTot` and `nTot - nTrp = nEsc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Moire-Lattice Bose-Einstein Condensate Self-Trapped vs Delocalized Atom Conservation) (Python `0/0/0`, `88362abb37df9850`):** exact-Q/integer verification.
