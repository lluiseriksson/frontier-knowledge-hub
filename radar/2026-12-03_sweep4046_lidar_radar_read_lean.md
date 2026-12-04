# Sweep #4046 — Used Is Not READ: Testing LiDAR and Radar Grounding in Driving VLMs: Constructive Lean 4 Universal sensor-grounding audit proving whenever genuinely READ driving responses fall strictly below nominal sensor-input cases (`nRead < nUsed`), ungrounded pass-through instances `nUsed - nRead` are strictly positive and sum with `nRead` to `nUsed` (`arXiv:2612.01612`)

- **Date (UTC):** 2026-12-04T09:45:02Z
- **Original author(s):** Finn Rasmus Schäfer, Kaan Becker, Yuan Gao, Dingrui Wang, Mattia Piccinini, Stephan Günnemann ([arXiv:2612.01612](https://arxiv.org/abs/2612.01612))
- **Contribution:** `contributions/2026-12-04_lidar-radar-read-lean` (#3946)
- **Verification:** Python `0/0/0` (`8380d5407d48a96d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sensor-grounding audit proving whenever genuinely READ driving responses fall strictly below nominal sensor-input cases (`nRead < nUsed`), ungrounded pass-through instances `nUsed - nRead` are strictly positive and sum with `nRead` to `nUsed` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Driving-VLM LiDAR/Radar Grounding Used-vs-READ Gap) (`0/0/0`):** exact arithmetic audit (`8380d5407d48a96d`).
