# RePin: Benchmarking Interaction-Grounded Object Memory in Egocentric Video: Constructive Lean 4 Universal object-memory update partition proving relocating `d <= s` previously static objects into interaction-updated slots preserves total tracked object inventory (`(m + d) + (s - d) = m + s`)

- **Original Paper:** Wenqi Jia, Junho Kim, James Matthew Rehg, [arXiv:2612.01173](https://arxiv.org/abs/2612.01173)
- **Date (UTC):** 2026-12-04T09:45:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5112cab2ef70053c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_repin_obj_mem_track.py`](src/verify_repin_obj_mem_track.py), [`lean/RepinObjMemTrack.lean`](lean/RepinObjMemTrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenqi Jia, Junho Kim, James Matthew Rehg ([arXiv:2612.01173](https://arxiv.org/abs/2612.01173), *RePin: Benchmarking Interaction-Grounded Object Memory in Egocentric Video*) study RePin: Benchmarking Interaction-Grounded Object Memory in Egocentric Video.

## Our Verified Contribution

1. **Universal object-memory update partition proving relocating `d <= s` previously static objects into interaction-updated slots preserves total tracked object inventory (`(m + d) + (s - d) = m + s`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RePin Egocentric Object-Memory Moved-vs-Static Conservation) (Python `0/0/0`, `5112cab2ef70053c`):** exact-Q/integer verification.
