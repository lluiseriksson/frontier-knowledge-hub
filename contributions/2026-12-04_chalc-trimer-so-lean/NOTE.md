# Spin-Orbit Coupling in Symmetry-Forbidden Reactions: A Selection Rule Tested on the Chalcogen Trimers: Constructive Lean 4 Universal Reaction-Channel Split proving total reactive crossing probability `pTot` partitioned into SOC-mediated symmetry-allowed intersystem crossing `1 <= pSoc` and spin-conserving pathway `pSym` (`pSoc + pSym = pTot`) satisfies `pSym < pTot` and `pTot - pSoc = pSym`.

- **Original Paper:** Shadan Ghassemi Tabrizi, [arXiv:2611.34375](https://arxiv.org/abs/2611.34375)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38d07e1e6f9bfefc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chalc_trimer_so.py`](src/verify_chalc_trimer_so.py), [`lean/ChalcTrimerSo.lean`](lean/ChalcTrimerSo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shadan Ghassemi Tabrizi ([arXiv:2611.34375](https://arxiv.org/abs/2611.34375), *Spin-Orbit Coupling in Symmetry-Forbidden Reactions: A Selection Rule Tested on the Chalcogen Trimers*) study Spin-Orbit Coupling in Symmetry-Forbidden Reactions: A Selection Rule Tested on the Chalcogen Trimers.

## Our Verified Contribution

1. **Universal Reaction-Channel Split proving total reactive crossing probability `pTot` partitioned into SOC-mediated symmetry-allowed intersystem crossing `1 <= pSoc` and spin-conserving pathway `pSym` (`pSoc + pSym = pTot`) satisfies `pSym < pTot` and `pTot - pSoc = pSym`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chalcogen-Trimer Spin-Orbit-Enabled Intersystem-Crossing vs Spin-Allowed Pathway Split) (Python `0/0/0`, `38d07e1e6f9bfefc`):** exact-Q/integer verification.
