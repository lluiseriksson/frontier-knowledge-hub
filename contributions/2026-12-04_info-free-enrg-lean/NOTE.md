# Efficient transduction of information into stored free energy: Constructive Lean 4 Universal Generalized Second-Law Dissipation Split proving stored free energy `dfSt <= infoIn` bounded by acquired mutual information splits exactly into stored free energy plus irreversible entropy production `dfSt + (infoIn - dfSt) = infoIn`, reaching reversible transduction iff `dfSt = infoIn`.

- **Original Paper:** Antonio Patrón Castro, Prithviraj Basak, Kensaku Chida, John Bechhoefer, David A. Sivak, [arXiv:2612.04599](https://arxiv.org/abs/2612.04599)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6daebf86cfdf49de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_info_free_enrg.py`](src/verify_info_free_enrg.py), [`lean/InfoFreeEnrg.lean`](lean/InfoFreeEnrg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antonio Patrón Castro, Prithviraj Basak, Kensaku Chida, John Bechhoefer, David A. Sivak ([arXiv:2612.04599](https://arxiv.org/abs/2612.04599), *Efficient transduction of information into stored free energy*) study Efficient transduction of information into stored free energy.

## Our Verified Contribution

1. **Universal Generalized Second-Law Dissipation Split proving stored free energy `dfSt <= infoIn` bounded by acquired mutual information splits exactly into stored free energy plus irreversible entropy production `dfSt + (infoIn - dfSt) = infoIn`, reaching reversible transduction iff `dfSt = infoIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Information-to-Free-Energy Second-Law Transduction Budget) (Python `0/0/0`, `6daebf86cfdf49de`):** exact-Q/integer verification.
