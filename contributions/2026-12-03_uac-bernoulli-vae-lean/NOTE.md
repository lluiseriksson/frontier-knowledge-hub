# Blind Equalization for Underwater Acoustic Channels Using Bernoulli Sparse Variational Autoencoders: Constructive Lean 4 Universal sparse-channel support partition proving an active multipath support `kAct <= LTot` splits the impulse response exactly into nonzero and zero taps (`kAct + (LTot - kAct) = LTot`)

- **Original Paper:** Kaixuan Cong, Jun Tao, Yulin Wang, [arXiv:2612.00882](https://arxiv.org/abs/2612.00882)
- **Date (UTC):** 2026-12-04T07:17:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cca714814e582f24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uac_bernoulli_vae.py`](src/verify_uac_bernoulli_vae.py), [`lean/UacBernoulliVae.lean`](lean/UacBernoulliVae.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaixuan Cong, Jun Tao, Yulin Wang ([arXiv:2612.00882](https://arxiv.org/abs/2612.00882), *Blind Equalization for Underwater Acoustic Channels Using Bernoulli Sparse Variational Autoencoders*) study Blind Equalization for Underwater Acoustic Channels Using Bernoulli Sparse Variational Autoencoders.

## Our Verified Contribution

1. **Universal sparse-channel support partition proving an active multipath support `kAct <= LTot` splits the impulse response exactly into nonzero and zero taps (`kAct + (LTot - kAct) = LTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Underwater Acoustic Bernoulli-Sparse Channel Tap-Support Partition) (Python `0/0/0`, `cca714814e582f24`):** exact-Q/integer verification.
