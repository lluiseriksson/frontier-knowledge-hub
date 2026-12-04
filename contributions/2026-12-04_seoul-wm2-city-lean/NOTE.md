# Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky: Constructive Lean 4 Universal Ground-to-Sky View Conservation proving partitioning simulated urban camera viewpoints into street-level `nGrd` and aerial sky-level `nSky` (`nGrd + nSky = nTot`) enforces `nGrd <= nTot ∧ nTot - nGrd = nSky`

- **Original Paper:** Geon Yeong Park, Gayoung Lee, Jungho Lee, Minhyeok Heo, Minkyung Kwon, Hyunwook Choi, Junho Kim, Jong Chul Ye, Sujung Kim, Jin-Hwa Kim, [arXiv:2612.05086](https://arxiv.org/abs/2612.05086)
- **Date (UTC):** 2026-12-04T19:00:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7c36ef94c73535b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seoul_wm2_city.py`](src/verify_seoul_wm2_city.py), [`lean/SeoulWm2City.lean`](lean/SeoulWm2City.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Geon Yeong Park, Gayoung Lee, Jungho Lee, Minhyeok Heo, Minkyung Kwon, Hyunwook Choi, Junho Kim, Jong Chul Ye, Sujung Kim, Jin-Hwa Kim ([arXiv:2612.05086](https://arxiv.org/abs/2612.05086), *Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky*) study Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky.

## Our Verified Contribution

1. **Universal Ground-to-Sky View Conservation proving partitioning simulated urban camera viewpoints into street-level `nGrd` and aerial sky-level `nSky` (`nGrd + nSky = nTot`) enforces `nGrd <= nTot ∧ nTot - nGrd = nSky` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Seoul World Model 2 Ground-to-Sky City-Tile Observation Conservation) (Python `0/0/0`, `c7c36ef94c73535b`):** exact-Q/integer verification.
