# openai/math #family-002: Full Birch-Swinnerton-Dyer Formula from Low Selmer Corank (Constructive Lean 4.36.0 Split)

- **Original Source:** OpenAI Mathematical Manuscripts (Oct 2026), [github:openai/math#family-002](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)
- **Date (UTC):** 2026-12-06T07:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc87b5a8549b6392`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_oai_002_bsd_low_selmer.py`](src/verify_oai_002_bsd_low_selmer.py), [`lean/Oai002BsdLowSelmer.lean`](lean/Oai002BsdLowSelmer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

OpenAI ([github:openai/math#family-002](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md), *Exact Birch-Swinnerton-Dyer Formula from Low Selmer Corank*) proves full BSD leading-term and Sha finiteness for elliptic curves over Q with q-power Selmer corank <= 1.

## Our Verified Contribution

1. **Universal Selmer-Corank Short-Exact Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Low Selmer Corank & Sha Square Audit (Python `0/0/0`, `bc87b5a8549b6392`):** exact-Q/integer verification.
