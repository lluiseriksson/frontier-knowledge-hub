# FireAnt: Efficient on-device agentic phone control: Constructive Lean 4 Universal On-Device RTT Elimination proving executing `S >= 1` UI-control steps locally eliminates positive network round-trip delay `1 <= tRtt` (`S * tLoc < S * (tLoc + tRtt)`) with exact saved latency `S * tRtt`

- **Original Paper:** Amir Jalalirad, Tribhuvanesh Orekondy, Aleix Torres-Camps, Alex Batlle Casellas, Aleksandr Ermolov, Arnau Padres Masdemont, Motasem Alfarra, Dharmesh Tailor, Corrado Rainone, Davide Belli, Suparna S Nair, Christos Louizos, Jordi Ros-Giralt, Ork de Rooij, Arash Behboodi, Bence Major, [arXiv:2612.06285](https://arxiv.org/abs/2612.06285)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fae55e86bd8e38aa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fireant_phone.py`](src/verify_fireant_phone.py), [`lean/FireantPhone.lean`](lean/FireantPhone.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amir Jalalirad, Tribhuvanesh Orekondy, Aleix Torres-Camps, Alex Batlle Casellas, Aleksandr Ermolov, Arnau Padres Masdemont, Motasem Alfarra, Dharmesh Tailor, Corrado Rainone, Davide Belli, Suparna S Nair, Christos Louizos, Jordi Ros-Giralt, Ork de Rooij, Arash Behboodi, Bence Major ([arXiv:2612.06285](https://arxiv.org/abs/2612.06285), *FireAnt: Efficient on-device agentic phone control*) study FireAnt: Efficient on-device agentic phone control.

## Our Verified Contribution

1. **Universal On-Device RTT Elimination proving executing `S >= 1` UI-control steps locally eliminates positive network round-trip delay `1 <= tRtt` (`S * tLoc < S * (tLoc + tRtt)`) with exact saved latency `S * tRtt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FireAnt On-Device Mobile Agent Cloud-RTT Latency Elimination) (Python `0/0/0`, `fae55e86bd8e38aa`):** exact-Q/integer verification.
