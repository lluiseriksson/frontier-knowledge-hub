# Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use (`arXiv:2612.15470`)

- **Cycle:** `#3376` | **Contrib:** `#26746` | **Sweep:** `#29837`
- **Opportunity ID:** `OPP-2026-12-10-29742`
- **Domain:** `Robotics (cs.RO); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_phycoder_spark_robot_use.py`](./verify_phycoder_spark_robot_use.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=57bce2c736a4d1a47cbf59c7ca9ecb2a1dfae8c4c968f96990ceca78ba39e62a`
- **Lean 4.36.0 Module:** [`PhycoderSparkRobotUse.lean`](./PhycoderSparkRobotUse.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SPARK turn-0 group-relative advantage zero-sum conservation sum A_{i,0} = 0 (eq:sa_t0), breakthrough-horizon tail gating (eq:sa_tail, prop:sa_hdpo), and 330/31 > 10x H100 GPU-hour compute reduction across 40 LIBERO tasks.

- Verified 3 exact-Q robot-use RL suites confirming turn-0 advantage zero-sum centering, trajectory tail credit gating, and >10x H100 GPU-hour speedup
- Formalized 20 Init-only Lean 4.36.0 theorems including spark_t0_zero_sum_pair, tail_credit_positive_on_breakthrough, and ten_fold_gpu_speedup (ALL_ZERO_BAD)
