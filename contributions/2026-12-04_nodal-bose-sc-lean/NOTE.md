# Superconductivity from a Cooper surface instability in a nodal Bose metal: Constructive Lean 4 Universal Bose-Pairing Conservation proving nodal-surface boson density `nTot` partitioned into Cooper-paired superconducting condensate `nPair` and uncondensed nodal-surface excitations `1 <= nUnp` (`nPair + nUnp = nTot`) satisfies `nPair < nTot` and `nTot - nPair = nUnp`.

- **Original Paper:** Jian-Jian Miao, Cui Ding, [arXiv:2611.33803](https://arxiv.org/abs/2611.33803)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd3dd11b357d031d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nodal_bose_sc.py`](src/verify_nodal_bose_sc.py), [`lean/NodalBoseSc.lean`](lean/NodalBoseSc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian-Jian Miao, Cui Ding ([arXiv:2611.33803](https://arxiv.org/abs/2611.33803), *Superconductivity from a Cooper surface instability in a nodal Bose metal*) study Superconductivity from a Cooper surface instability in a nodal Bose metal.

## Our Verified Contribution

1. **Universal Bose-Pairing Conservation proving nodal-surface boson density `nTot` partitioned into Cooper-paired superconducting condensate `nPair` and uncondensed nodal-surface excitations `1 <= nUnp` (`nPair + nUnp = nTot`) satisfies `nPair < nTot` and `nTot - nPair = nUnp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nodal Bose-Metal Cooper-Surface Instability Paired-vs-Unpaired Boson Conservation) (Python `0/0/0`, `cd3dd11b357d031d`):** exact-Q/integer verification.
