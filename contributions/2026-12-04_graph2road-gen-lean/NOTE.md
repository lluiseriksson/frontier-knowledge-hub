# Graph2Road: Remote Sensing Image Generation in Overpass Scenes Guided by Road Graphs: Constructive Lean 4 Universal Overpass Road-Graph Conservation proving ground-level road segments `eGrd` plus elevated overpass segments `eElev >= 1` (`eGrd + eElev = eTot`) enforce `eGrd < eTot ∧ eTot - eGrd = eElev`

- **Original Paper:** Pan Yin, Haotong Cai, Shuai Yang, Datao Tang, Yuntao Shou, Hao Wang, Kaiyu Li, Cong Zhao, Xiangyong Cao, [arXiv:2612.05330](https://arxiv.org/abs/2612.05330)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b042eed79fa16626`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph2road_gen.py`](src/verify_graph2road_gen.py), [`lean/Graph2roadGen.lean`](lean/Graph2roadGen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pan Yin, Haotong Cai, Shuai Yang, Datao Tang, Yuntao Shou, Hao Wang, Kaiyu Li, Cong Zhao, Xiangyong Cao ([arXiv:2612.05330](https://arxiv.org/abs/2612.05330), *Graph2Road: Remote Sensing Image Generation in Overpass Scenes Guided by Road Graphs*) study Graph2Road: Remote Sensing Image Generation in Overpass Scenes Guided by Road Graphs.

## Our Verified Contribution

1. **Universal Overpass Road-Graph Conservation proving ground-level road segments `eGrd` plus elevated overpass segments `eElev >= 1` (`eGrd + eElev = eTot`) enforce `eGrd < eTot ∧ eTot - eGrd = eElev` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Graph2Road Multi-Level Overpass Road-Graph Edge Conservation) (Python `0/0/0`, `b042eed79fa16626`):** exact-Q/integer verification.
