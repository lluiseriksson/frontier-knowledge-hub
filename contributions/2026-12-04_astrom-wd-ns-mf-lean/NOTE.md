# The Astrometric Companion Mass Function: Two white dwarf -- neutron star candidates and a tool for finding white dwarf -- black hole binaries: Constructive Lean 4 Universal Compact-Binary Mass Partition proving a visible white dwarf `1 <= mWd` paired with a dark NS/BH companion `mComp` (`mWd + mComp = mTot`) satisfies `mComp < mTot` and `mTot - mWd = mComp`.

- **Original Paper:** Gijs Nelemans, Paul Groot, Anthony G. A. Brown et al., [arXiv:2611.36976](https://arxiv.org/abs/2611.36976)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`edeec78d66bdbddc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_astrom_wd_ns_mf.py`](src/verify_astrom_wd_ns_mf.py), [`lean/AstromWdNsMf.lean`](lean/AstromWdNsMf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gijs Nelemans, Paul Groot, Anthony G. A. Brown et al. ([arXiv:2611.36976](https://arxiv.org/abs/2611.36976), *The Astrometric Companion Mass Function: Two white dwarf -- neutron star candidates and a tool for finding white dwarf -- black hole binaries*) study The Astrometric Companion Mass Function: Two white dwarf -- neutron star candidates and a tool for finding white dwarf -- black hole binaries.

## Our Verified Contribution

1. **Universal Compact-Binary Mass Partition proving a visible white dwarf `1 <= mWd` paired with a dark NS/BH companion `mComp` (`mWd + mComp = mTot`) satisfies `mComp < mTot` and `mTot - mWd = mComp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Astrometric White-Dwarf Compact-Companion Binary Mass Conservation) (Python `0/0/0`, `edeec78d66bdbddc`):** exact-Q/integer verification.
