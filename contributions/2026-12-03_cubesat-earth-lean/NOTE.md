# Software-Defined Earth Sensor for Precision Attitude Determination in CubeSats: AI-Driven Landmark Recognition and FPGA-Accelerated Visual Navigation: Constructive Lean 4 Universal onboard-latency dominance proving FPGA landmark inference (`tFpga < tCpu`) strictly reduces attitude-update compute across `1 <= F` orbital image frames (`F * tFpga < F * tCpu`)

- **Original Paper:** Kaan Göktürk, Esra Cengiz, Yakup Kaplan, Omer Burak Iskender, Alim Rüstem Aslan, [arXiv:2612.01268](https://arxiv.org/abs/2612.01268)
- **Date (UTC):** 2026-12-04T07:17:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2e46e11ba0547d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cubesat_earth.py`](src/verify_cubesat_earth.py), [`lean/CubesatEarth.lean`](lean/CubesatEarth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaan Göktürk, Esra Cengiz, Yakup Kaplan, Omer Burak Iskender, Alim Rüstem Aslan ([arXiv:2612.01268](https://arxiv.org/abs/2612.01268), *Software-Defined Earth Sensor for Precision Attitude Determination in CubeSats: AI-Driven Landmark Recognition and FPGA-Accelerated Visual Navigation*) study Software-Defined Earth Sensor for Precision Attitude Determination in CubeSats: AI-Driven Landmark Recognition and FPGA-Accelerated Visual Navigation.

## Our Verified Contribution

1. **Universal onboard-latency dominance proving FPGA landmark inference (`tFpga < tCpu`) strictly reduces attitude-update compute across `1 <= F` orbital image frames (`F * tFpga < F * tCpu`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CubeSat FPGA-Accelerated Earth-Sensor Attitude-Determination Latency Dominance) (Python `0/0/0`, `c2e46e11ba0547d3`):** exact-Q/integer verification.
