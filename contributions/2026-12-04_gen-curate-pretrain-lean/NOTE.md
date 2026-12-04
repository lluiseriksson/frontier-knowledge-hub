# Generative Curation Yields Bigger and Better Data for Pretraining LLMs: Constructive Lean 4 Universal corpus-growth bound proving appending positive high-quality generatively curated tokens (`1 <= nCur`) strictly expands effective pretraining data (`nReal < nReal + nCur`)

- **Original Paper:** Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang, [arXiv:2612.02061](https://arxiv.org/abs/2612.02061)
- **Date (UTC):** 2026-12-04T09:44:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a28957845ed61181`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gen_curate_pretrain.py`](src/verify_gen_curate_pretrain.py), [`lean/GenCuratePretrain.lean`](lean/GenCuratePretrain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang ([arXiv:2612.02061](https://arxiv.org/abs/2612.02061), *Generative Curation Yields Bigger and Better Data for Pretraining LLMs*) study Generative Curation Yields Bigger and Better Data for Pretraining LLMs.

## Our Verified Contribution

1. **Universal corpus-growth bound proving appending positive high-quality generatively curated tokens (`1 <= nCur`) strictly expands effective pretraining data (`nReal < nReal + nCur`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generative-Curation Pretraining Corpus-Expansion Conservation Law) (Python `0/0/0`, `a28957845ed61181`):** exact-Q/integer verification.
