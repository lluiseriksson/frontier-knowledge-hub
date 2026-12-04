# Used Is Not READ: Testing LiDAR and Radar Grounding in Driving VLMs: Constructive Lean 4 Universal sensor-grounding audit proving whenever genuinely READ driving responses fall strictly below nominal sensor-input cases (`nRead < nUsed`), ungrounded pass-through instances `nUsed - nRead` are strictly positive and sum with `nRead` to `nUsed`

- **Original Paper:** Finn Rasmus Schäfer, Kaan Becker, Yuan Gao, Dingrui Wang, Mattia Piccinini, Stephan Günnemann, [arXiv:2612.01612](https://arxiv.org/abs/2612.01612)
- **Date (UTC):** 2026-12-04T09:45:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8380d5407d48a96d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lidar_radar_read.py`](src/verify_lidar_radar_read.py), [`lean/LidarRadarRead.lean`](lean/LidarRadarRead.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Finn Rasmus Schäfer, Kaan Becker, Yuan Gao, Dingrui Wang, Mattia Piccinini, Stephan Günnemann ([arXiv:2612.01612](https://arxiv.org/abs/2612.01612), *Used Is Not READ: Testing LiDAR and Radar Grounding in Driving VLMs*) study Used Is Not READ: Testing LiDAR and Radar Grounding in Driving VLMs.

## Our Verified Contribution

1. **Universal sensor-grounding audit proving whenever genuinely READ driving responses fall strictly below nominal sensor-input cases (`nRead < nUsed`), ungrounded pass-through instances `nUsed - nRead` are strictly positive and sum with `nRead` to `nUsed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Driving-VLM LiDAR/Radar Grounding Used-vs-READ Gap) (Python `0/0/0`, `8380d5407d48a96d`):** exact-Q/integer verification.
