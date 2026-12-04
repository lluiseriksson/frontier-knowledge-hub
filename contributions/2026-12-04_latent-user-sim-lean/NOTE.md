# Robust LLM-based User Simulation With Trained Latent-State Dynamics: Constructive Lean 4 Universal latent-rollout progression proving advancing one user-simulation interaction of positive latent step `1 <= dt` strictly increments cumulative horizon (`t0 + k * dt < t0 + (k + 1) * dt`)

- **Original Paper:** Martin Mladenov, Jihwan Jeong, Hubert Pham, Anushya Subbiah, Craig Boutilier, [arXiv:2612.02238](https://arxiv.org/abs/2612.02238)
- **Date (UTC):** 2026-12-04T09:44:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8cfd54b396eea0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_latent_user_sim.py`](src/verify_latent_user_sim.py), [`lean/LatentUserSim.lean`](lean/LatentUserSim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin Mladenov, Jihwan Jeong, Hubert Pham, Anushya Subbiah, Craig Boutilier ([arXiv:2612.02238](https://arxiv.org/abs/2612.02238), *Robust LLM-based User Simulation With Trained Latent-State Dynamics*) study Robust LLM-based User Simulation With Trained Latent-State Dynamics.

## Our Verified Contribution

1. **Universal latent-rollout progression proving advancing one user-simulation interaction of positive latent step `1 <= dt` strictly increments cumulative horizon (`t0 + k * dt < t0 + (k + 1) * dt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Latent-State LLM User-Simulation Trajectory-Horizon Step Law) (Python `0/0/0`, `e8cfd54b396eea0b`):** exact-Q/integer verification.
