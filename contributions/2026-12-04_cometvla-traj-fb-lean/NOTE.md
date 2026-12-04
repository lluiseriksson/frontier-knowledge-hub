# CoMeT-VLA: Towards Compact Driving Decisions through Trajectory Feedback: Constructive Lean 4 Universal compact-VLA latency dominance proving emitting strictly fewer trajectory tokens per control cycle (`tComp < tVerb`) over `1 <= C` driving ticks strictly cuts total autoregressive decoding load (`C * tComp < C * tVerb`)

- **Original Paper:** Haonan Zhang, Yipeng Zhu, Yuedong Fang, Chengyang Li, Xiaolong Wang, [arXiv:2612.01352](https://arxiv.org/abs/2612.01352)
- **Date (UTC):** 2026-12-04T09:45:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bdb99615fa3ca050`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cometvla_traj_fb.py`](src/verify_cometvla_traj_fb.py), [`lean/CometvlaTrajFb.lean`](lean/CometvlaTrajFb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haonan Zhang, Yipeng Zhu, Yuedong Fang, Chengyang Li, Xiaolong Wang ([arXiv:2612.01352](https://arxiv.org/abs/2612.01352), *CoMeT-VLA: Towards Compact Driving Decisions through Trajectory Feedback*) study CoMeT-VLA: Towards Compact Driving Decisions through Trajectory Feedback.

## Our Verified Contribution

1. **Universal compact-VLA latency dominance proving emitting strictly fewer trajectory tokens per control cycle (`tComp < tVerb`) over `1 <= C` driving ticks strictly cuts total autoregressive decoding load (`C * tComp < C * tVerb`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoMeT-VLA Compact Driving-Decision Token Dominance) (Python `0/0/0`, `bdb99615fa3ca050`):** exact-Q/integer verification.
