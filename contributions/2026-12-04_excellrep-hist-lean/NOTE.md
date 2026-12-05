# ExCellRep: Explicit Cellular Representations for Biologically Grounded Molecular Prediction from Histology: Constructive Lean 4 Universal 3-Lineage Cellular Conservation proving partitioning `tot` segmented nuclei into epithelial (`ep`), immune (`im`), and stromal (`st`) compartments enforces `max ep (max im st) <= tot <= 3 * max ep (max im st)`

- **Original Paper:** Bangxu Tian, Vinaya Gunasri, Delmiro Fernandez-Reyes, Petru Manescu, [arXiv:2612.06177](https://arxiv.org/abs/2612.06177)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7edfb8f55836c82f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_excellrep_hist.py`](src/verify_excellrep_hist.py), [`lean/ExcellrepHist.lean`](lean/ExcellrepHist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bangxu Tian, Vinaya Gunasri, Delmiro Fernandez-Reyes, Petru Manescu ([arXiv:2612.06177](https://arxiv.org/abs/2612.06177), *ExCellRep: Explicit Cellular Representations for Biologically Grounded Molecular Prediction from Histology*) study ExCellRep: Explicit Cellular Representations for Biologically Grounded Molecular Prediction from Histology.

## Our Verified Contribution

1. **Universal 3-Lineage Cellular Conservation proving partitioning `tot` segmented nuclei into epithelial (`ep`), immune (`im`), and stromal (`st`) compartments enforces `max ep (max im st) <= tot <= 3 * max ep (max im st)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ExCellRep Histology Multi-Lineage Cellular-Count Conservation Envelope) (Python `0/0/0`, `7edfb8f55836c82f`):** exact-Q/integer verification.
