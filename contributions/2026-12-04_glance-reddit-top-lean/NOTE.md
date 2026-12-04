# Glance: Visualising Reddit with Topics Over Time: Constructive Lean 4 Universal Temporal-Bucket Topic Conservation proving posts in a time slice partitioned across top topics `c1 + c2 + cRest = cTot` satisfy `c1 + c2 <= cTot ∧ cTot - (c1 + c2) = cRest`

- **Original Paper:** Dipendra Singh Mal, Anshit Verma, Yashwant Singh, Asha Gutlapalli, Jaylen Alexandra Williams, [arXiv:2612.04910](https://arxiv.org/abs/2612.04910)
- **Date (UTC):** 2026-12-04T18:59:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3d89950704e59da2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glance_reddit_top.py`](src/verify_glance_reddit_top.py), [`lean/GlanceRedditTop.lean`](lean/GlanceRedditTop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dipendra Singh Mal, Anshit Verma, Yashwant Singh, Asha Gutlapalli, Jaylen Alexandra Williams ([arXiv:2612.04910](https://arxiv.org/abs/2612.04910), *Glance: Visualising Reddit with Topics Over Time*) study Glance: Visualising Reddit with Topics Over Time.

## Our Verified Contribution

1. **Universal Temporal-Bucket Topic Conservation proving posts in a time slice partitioned across top topics `c1 + c2 + cRest = cTot` satisfy `c1 + c2 <= cTot ∧ cTot - (c1 + c2) = cRest` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Glance Temporal Reddit Topic-Distribution Conservation) (Python `0/0/0`, `3d89950704e59da2`):** exact-Q/integer verification.
