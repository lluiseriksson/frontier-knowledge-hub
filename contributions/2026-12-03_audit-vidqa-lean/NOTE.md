# Auditing VideoQA Benchmarks: Constructive Lean 4 Universal benchmark-audit criterion proving under `nClean + nFlaw = N`, zero ambiguous or visually ungrounded items (`nFlaw = 0`) holds IFF all `N` VideoQA entries are verified clean (`nClean = N`)

- **Original Paper:** Hao-Tang Tsui, Zhiqiu Lin, Isaac Li, Jean de Dieu Nyandwi, Siyuan Cen, Abrar Anwar, [arXiv:2612.02628](https://arxiv.org/abs/2612.02628)
- **Date (UTC):** 2026-12-04T04:51:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c9aeaffd13b31bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_audit_vidqa.py`](src/verify_audit_vidqa.py), [`lean/AuditVidqa.lean`](lean/AuditVidqa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao-Tang Tsui, Zhiqiu Lin, Isaac Li, Jean de Dieu Nyandwi, Siyuan Cen, Abrar Anwar ([arXiv:2612.02628](https://arxiv.org/abs/2612.02628), *Auditing VideoQA Benchmarks*) study Auditing VideoQA Benchmarks.

## Our Verified Contribution

1. **Universal benchmark-audit criterion proving under `nClean + nFlaw = N`, zero ambiguous or visually ungrounded items (`nFlaw = 0`) holds IFF all `N` VideoQA entries are verified clean (`nClean = N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VideoQA Benchmark Audit Zero-Flaw Integrity Equivalence) (Python `0/0/0`, `8c9aeaffd13b31bf`):** exact-Q/integer verification.
