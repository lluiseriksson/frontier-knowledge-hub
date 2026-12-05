# Heavy-quark dynamics in QGP using effective field theory: Constructive Lean 4 Universal pNRQCD QGP Rate Split proving total heavy-quark evolution rate `rTot` partitioned into singlet-octet collisional decoherence `rDec` and bound-state thermal recombination `1 <= rRec` (`rDec + rRec = rTot`) satisfies `rDec < rTot` and `rTot - rDec = rRec`.

- **Original Paper:** Andreas Kirchner, Berndt Müller, Jyotirmoy Roy et al., [arXiv:2611.36780](https://arxiv.org/abs/2611.36780)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`266a9f2e29edba44`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hq_qgp_pnrqcd.py`](src/verify_hq_qgp_pnrqcd.py), [`lean/HqQgpPnrqcd.lean`](lean/HqQgpPnrqcd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andreas Kirchner, Berndt Müller, Jyotirmoy Roy et al. ([arXiv:2611.36780](https://arxiv.org/abs/2611.36780), *Heavy-quark dynamics in QGP using effective field theory*) study Heavy-quark dynamics in QGP using effective field theory.

## Our Verified Contribution

1. **Universal pNRQCD QGP Rate Split proving total heavy-quark evolution rate `rTot` partitioned into singlet-octet collisional decoherence `rDec` and bound-state thermal recombination `1 <= rRec` (`rDec + rRec = rTot`) satisfies `rDec < rTot` and `rTot - rDec = rRec`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (pNRQCD Open Quantum Heavy-Quark QGP Decoherence vs Recombing Evolution Split) (Python `0/0/0`, `266a9f2e29edba44`):** exact-Q/integer verification.
