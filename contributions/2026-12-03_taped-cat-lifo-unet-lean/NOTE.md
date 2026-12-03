# Grab, Drop, Glue (Heterogeneous Taped Categories for Deep Learning): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal LIFO Tape Push/Pop Exact Round-Trip, 2-Level UNet Skip Reversal & Depth Conservation

- **Original Paper:** Vincent Abbott, Gioele Zardini, [arXiv:2612.04311](https://arxiv.org/abs/2612.04311)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c95cc3ea912426b3`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_taped_cat_lifo_unet.py`](src/verify_taped_cat_lifo_unet.py), [`lean/TapedCatLifoUnet.lean`](lean/TapedCatLifoUnet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vincent Abbott and Gioele Zardini ([arXiv:2612.04311](https://arxiv.org/abs/2612.04311), *Grab, Drop, Glue: Formalizing Deep Learning's Data Flows*) introduce heterogeneous taped categories capturing broadcasting, parameter loading, backpropagation caching, and LIFO UNet skip-connection tapes.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal LIFO Tape Push/Pop Exact Round-Trip (`tapePop (tapePush x t) = some (x, t)`), Nested 2-Level UNet Skip-Connection LIFO Order Reversal & Tape-Depth Conservation (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves exact LIFO dataflow algebra with zero axioms.
2. **Exact-Q 4-Layer UNet LIFO Skip-Connection Audit (Python `0/0/0`):** checks exact reverse pop order and empty final tape.
