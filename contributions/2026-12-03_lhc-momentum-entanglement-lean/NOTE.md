# Entanglement Among Particle Momenta at the LHC: Constructive Lean 4 Universal Bell-Mixture Concurrence Identity (2p-D)^2 = D^2-4p(D-p), Universal CHSH Violation Threshold & Zero-Axiom [] H->ZZ* vs t-tbar Kernel

- **Original Paper:** Marco Fabbrichesi, Roberto Floreanini, Luca Marzola, [arXiv:2612.03829](https://arxiv.org/abs/2612.03829)
- **Date (UTC):** 2026-12-03T12:59:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0e0e99b4213cebf`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lhc_momentum_entanglement.py`](src/verify_lhc_momentum_entanglement.py), [`lean/LhcMomentumEntanglement.lean`](lean/LhcMomentumEntanglement.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marco Fabbrichesi, Roberto Floreanini, and Luca Marzola ([arXiv:2612.03829](https://arxiv.org/abs/2612.03829), *A study of entanglement among particle momenta, II: Z bosons, top quarks and jets at the LHC*) analyze hemispherical-projection two-qubit momentum entanglement for Higgs decays, top-quark pairs, and jets at the LHC.

## Our Verified Contribution

1. **Universal Bell-Mixture Squared Concurrence Identity `(2p - D)^2 = D^2 - 4p(D - p) >= 0`, Universal CHSH Violation Threshold (`7*w > 5*D -> 14*w > 10*D` and `8*w^2 > 4*D^2`) & Zero-Axiom `[]` LHC Bell-State vs `q qbar -> t tbar` Mixture Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively concurrence and Bell-CHSH violation thresholds.
2. **LHC Pure Bell (`H->ZZ*`), `q qbar -> t tbar` Bell Mixture (`p=9/10`), Threshold (`p=6/7`) & Equal-Mixture Separability Audit (Python `0/0/0`):** certifies exact rational entanglement metrics.
