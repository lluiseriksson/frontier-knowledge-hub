# Inference of Dominance effects from Evolving Diploid Populations: Constructive Lean 4 Universal Diploid Allele-Count Identity proving genotype counts `(nAA, nAB, nBB)` conserve total chromosome copies `(2 * nAA + nAB) + (2 * nBB + nAB) = 2 * (nAA + nAB + nBB)` with even total allele count.

- **Original Paper:** Hong-Li Zeng, Erik Aurell, [arXiv:2612.05379](https://arxiv.org/abs/2612.05379)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46486845f00d33ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diploid_dom_inf.py`](src/verify_diploid_dom_inf.py), [`lean/DiploidDomInf.lean`](lean/DiploidDomInf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hong-Li Zeng, Erik Aurell ([arXiv:2612.05379](https://arxiv.org/abs/2612.05379), *Inference of Dominance effects from Evolving Diploid Populations*) study Inference of Dominance effects from Evolving Diploid Populations.

## Our Verified Contribution

1. **Universal Diploid Allele-Count Identity proving genotype counts `(nAA, nAB, nBB)` conserve total chromosome copies `(2 * nAA + nAB) + (2 * nBB + nAB) = 2 * (nAA + nAB + nBB)` with even total allele count. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diploid Population Allele-Copy Conservation Identity) (Python `0/0/0`, `46486845f00d33ed`):** exact-Q/integer verification.
