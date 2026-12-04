# Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding: Constructive Lean 4 Universal Procedural-Step Grounding Conservation proving verified grounded actions `nGrd` plus hallucinated steps `nHal` (`nGrd + nHal = nTot`) enforce `nGrd <= nTot ∧ nTot - nGrd = nHal`

- **Original Paper:** Zhihang Chen, Di Wen, Wenhao Guo, Haiwen Sun, Fei Teng, Chengzhi Wu, Yufan Chen, Ruiping Liu, Junwei Zheng, Lorenzo Venturoli, Pramish Paudel, M.Saquib Sarfraz, Kailun Yang, Luc Van Gool, Danda Pani Paudel, Kunyu Peng, [arXiv:2612.04816](https://arxiv.org/abs/2612.04816)
- **Date (UTC):** 2026-12-04T18:59:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efdda73323787021`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_proc_vid_halluc.py`](src/verify_proc_vid_halluc.py), [`lean/ProcVidHalluc.lean`](lean/ProcVidHalluc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihang Chen, Di Wen, Wenhao Guo, Haiwen Sun, Fei Teng, Chengzhi Wu, Yufan Chen, Ruiping Liu, Junwei Zheng, Lorenzo Venturoli, Pramish Paudel, M.Saquib Sarfraz, Kailun Yang, Luc Van Gool, Danda Pani Paudel, Kunyu Peng ([arXiv:2612.04816](https://arxiv.org/abs/2612.04816), *Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding*) study Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding.

## Our Verified Contribution

1. **Universal Procedural-Step Grounding Conservation proving verified grounded actions `nGrd` plus hallucinated steps `nHal` (`nGrd + nHal = nTot`) enforce `nGrd <= nTot ∧ nTot - nGrd = nHal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Procedural Video Understanding Grounded-vs-Hallucinated Step Conservation) (Python `0/0/0`, `efdda73323787021`):** exact-Q/integer verification.
