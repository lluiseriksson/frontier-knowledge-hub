# Age of Information in Feedback-Free Random Access Channels: Constructive Lean 4 Universal 2-User Slotted ALOHA Optimum q* = 1/2, Universal Inductive AoI Sawtooth Sum 2*Sum = T(T+1) & Zero-Axiom [] 3-User / Priority Kernel

- **Original Paper:** Yuqing Zhu, Yan Lin, Yuan-Hsun Lo, Kenneth W. Shum, Yijin Zhang, [arXiv:2612.03090](https://arxiv.org/abs/2612.03090)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c3cba6866295905`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_aoi_random_access_aloha.py`](src/verify_aoi_random_access_aloha.py), [`lean/AoIRandomAccessAloha.lean`](lean/AoIRandomAccessAloha.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuqing Zhu, Yan Lin, Yuan-Hsun Lo, Kenneth W. Shum, and Yijin Zhang ([arXiv:2612.03090](https://arxiv.org/abs/2612.03090), *Age of Information in Random Access Channels Without Feedback*) analyze user prioritization and average Age of Information (AAoI) in feedback-free slotted random-access channels.

## Our Verified Contribution

1. **Universal 2-User Slotted ALOHA Optimal Rate `q* = 1/2` (`D^2 - 4q(D-q) = (2q-D)^2 >= 0`, `AAoI >= 4`), Universal Inductive AoI Sawtooth Integral `2 * sum_{t=1}^T t = T(T+1)` & Zero-Axiom `[]` 3-User `q* = 1/3` (`4/27 > 1/8`) + Priority Throughput Gain (`5/8 > 1/2`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact random-access AoI optimality and priority separation.
2. **`N = 2..5` Optimal ALOHA Rate `q* = 1/N`, 2-User Prioritization (`p1 = 9/16, AAoI1 = 16/9 < 4`) & Sawtooth Cycle Audit (Python `0/0/0`):** certifies exact rational AoI bounds.
