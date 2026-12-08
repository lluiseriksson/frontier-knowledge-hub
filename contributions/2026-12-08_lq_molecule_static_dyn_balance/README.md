# Cycle #2182 — LQ-Molecule Total Loss Dominance & RMS Rescaling (`arXiv:2612.11317`)

- **Paper:** Yi Wang, Xincheng Zeng, Sihao Yuan, Shimian Li, Tianyu Zhao, Yilin Han, Zhixiang Ren, *LQ-Molecule: Modeling all-atom biomolecular dynamics*, [`arXiv:2612.11317`](https://arxiv.org/abs/2612.11317) (`q-bio.BM`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_lq_molecule_static_dyn_balance.py`](./verify_lq_molecule_static_dyn_balance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LqMoleculeStaticDynBalance.lean`](./lean/LqMoleculeStaticDynBalance.lean)

## Verified Core Results
1. **Multi-Term Biomolecular Loss (`eq:L_total`):** Exact rational checks on $\mathcal{L}_{\mathrm{total}} = w_{\mathrm{EDM}}\mathcal{L}_{\mathrm{EDM}} + w_{\mathrm{lddt}}\mathcal{L}_{\mathrm{smooth\text{-}LDDT}} + w_{\mathrm{bond}}\mathcal{L}_{\mathrm{bond}} + \mathcal{L}_{\mathrm{aux}}$ termwise nonnegativity and single-component dominance bounds.
2. **RMS-Matched Dynamic Injection Gate (`z_static + alpha_z ...`):** Exact checks on $z \leftarrow z_{\mathrm{static}} + \alpha_z \frac{\mathrm{RMS}_s}{\mathrm{RMS}_d + \epsilon} z_{\mathrm{dyn}}$ preserving static latent embeddings at $\alpha_z = 0$ or $z_{\mathrm{dyn}} = 0$.
