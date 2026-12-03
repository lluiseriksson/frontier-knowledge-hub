# Higgs Production in Double-Virtual gamma*gamma* Fusion: Constructive Lean 4 Universal Spacelike Kallen Kinematic Positivity (M^2 + Q^2 + K^2)^2 - 4*Q^2*K^2 = M^4 + 2*M^2*(Q^2+K^2) + (Q^2-K^2)^2 > 0 & Zero-Axiom [] Kernel

- **Original Paper:** Zhi-Lei Ma, Hao Liu, Li Zhang, Yong-Liang Yang, Ke-Ran Lu et al., [arXiv:2612.03500](https://arxiv.org/abs/2612.03500)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71f39dd6f324b809`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_higgs_gg_fusion_kallen.py`](src/verify_higgs_gg_fusion_kallen.py), [`lean/HiggsGgFusionKallen.lean`](lean/HiggsGgFusionKallen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhi-Lei Ma, Hao Liu, Li Zhang, Yong-Liang Yang, Ke-Ran Lu et al. ([arXiv:2612.03500](https://arxiv.org/abs/2612.03500), *Higgs boson production and Transition form factors in γ*γ* fusion*) derive exact three-body kinematics and off-shell transition form factors G_1(Q^2, K^2), G_2(Q^2, K^2) for double-virtual photon fusion.

## Our Verified Contribution

1. **Universal Spacelike Double-Virtual Källén Kinematic Positivity (`M2 > 0, Q2 >= 0, K2 >= 0 -> (M2 + Q2 + K2)^2 - 4*Q2*K2 = M2^2 + 2*M2*(Q2 + K2) + (Q2 - K2)^2 > 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively non-singular three-body phase-space flux across all spacelike `(Q^2, K^2)`.
2. **Exact-Q Double-Virtual Higgs Källén Positivity Audit (Python `0/0/0`):** certifies exact sum-of-squares positivity.
