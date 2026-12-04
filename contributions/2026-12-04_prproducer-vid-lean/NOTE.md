# PRProducer: Automated Video Creation with a Human-Like Creative Workflow: Constructive Lean 4 Universal Storyboard Duration-Trim Identity proving trimming `delta >= 1` frames (`delta <= s2`) from an interior scene strictly shortens total cut length `s1 + (s2 - delta) + s3 < s1 + s2 + s3` by exact `delta`

- **Original Paper:** Tingshu Mou, Jiayu Li, Xincheng Shuai, Wei Cheng, Yixiao Fang, Xianfang Zeng, Yuchen Zhang, Yiying Yang, Tiehua Zhang, Gang Yu, Xingjun Ma, [arXiv:2612.05608](https://arxiv.org/abs/2612.05608)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8144df06e2da5ff5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prproducer_vid.py`](src/verify_prproducer_vid.py), [`lean/PrproducerVid.lean`](lean/PrproducerVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tingshu Mou, Jiayu Li, Xincheng Shuai, Wei Cheng, Yixiao Fang, Xianfang Zeng, Yuchen Zhang, Yiying Yang, Tiehua Zhang, Gang Yu, Xingjun Ma ([arXiv:2612.05608](https://arxiv.org/abs/2612.05608), *PRProducer: Automated Video Creation with a Human-Like Creative Workflow*) study PRProducer: Automated Video Creation with a Human-Like Creative Workflow.

## Our Verified Contribution

1. **Universal Storyboard Duration-Trim Identity proving trimming `delta >= 1` frames (`delta <= s2`) from an interior scene strictly shortens total cut length `s1 + (s2 - delta) + s3 < s1 + s2 + s3` by exact `delta` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PRProducer Multi-Scene Video Storyboard Duration Conservation) (Python `0/0/0`, `8144df06e2da5ff5`):** exact-Q/integer verification.
