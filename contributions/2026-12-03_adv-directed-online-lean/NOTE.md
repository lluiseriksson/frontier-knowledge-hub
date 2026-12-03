# A Theory of Adversary-Directed Online Learning: Constructive Lean 4 Universal Mistake-Bound Ordering & Realizable-vs-Agnostic Regret Separation

- **Original Paper:** Steve Hanneke, Amirreza Shaeiri, [arXiv:2612.00319](https://arxiv.org/abs/2612.00319)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`730a86d0497200f8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adv_directed_online.py`](src/verify_adv_directed_online.py), [`lean/AdvDirectedOnline.lean`](lean/AdvDirectedOnline.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Steve Hanneke, Amirreza Shaeiri ([arXiv:2612.00319](https://arxiv.org/abs/2612.00319), *A Theory of Adversary-Directed Online Learning*) introduce adversary-directed online learning where instances are known in advance and prove exact regret trichotomy and realizable dichotomy.

## Our Verified Contribution

1. **Universal Mistake-Bound Ordering & Realizable-vs-Agnostic Regret Separation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Adversary-Directed Online Mistake & Regret Audit (Python `0/0/0`, `730a86d0497200f8`):** exact-Q/integer verification.
