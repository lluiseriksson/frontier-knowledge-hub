# Cycle #2081 — CoMP-NOMA UAV Kinematic Envelope & Sufficient SIC Power Ordering (`arXiv:2612.11640`)

- **Paper:** Muhammad Iqbal, Tabinda Ashraf, Mohaned Adel Alamer et al., *DRL for Joint UAV Trajectory, Active RIS Configuration, and Power Control in CoMP Networks*, [`arXiv:2612.11640`](https://arxiv.org/abs/2612.11640) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_comp_noma_uav_sic_bounds.py`](./verify_comp_noma_uav_sic_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CompNomaUavSicBounds.lean`](./lean/CompNomaUavSicBounds.lean)

## Verified Core Results
1. **Sufficient NOMA SIC Ordering Condition (`main.tex` Lemma):** Exact rational verification that under ascending effective channel gain `|h_1|^2 < |h_2|^2`, allocating power `p_1 >= Gamma_th (|h_1|^2 p_2 + sigma^2) / |h_1|^2` ensures decoding SINR for weak user `k_1` satisfies `SINR >= Gamma_th` identically.
2. **UAV Trajectory Speed & Altitude Enclosures (`main.tex`):** Exact checks on step-speed bounds `||r[t+1] - r[t]||_2^2 <= (v_max dt)^2`, altitude box `[H_min, H_max]`, and collision separation `>= d_min^2`.
