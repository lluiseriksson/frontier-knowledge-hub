# Domination and 2-factored domination numbers of a graph: Constructive Lean 4 Universal 2-Factored Domination Gap proving classical domination `gDom <= g2Fac` satisfies `gDom + (g2Fac - gDom) = g2Fac`, attaining equality (`gDom = g2Fac`) iff 2-factor excess vanishes (`g2Fac - gDom = 0`)

- **Original Paper:** Pawaton Kaemawichanurat, Moe Moe Oo, Thap Panitanarak, [arXiv:2612.05115](https://arxiv.org/abs/2612.05115)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`08b1ca0442a414ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dom_2fact_graph.py`](src/verify_dom_2fact_graph.py), [`lean/Dom2factGraph.lean`](lean/Dom2factGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pawaton Kaemawichanurat, Moe Moe Oo, Thap Panitanarak ([arXiv:2612.05115](https://arxiv.org/abs/2612.05115), *Domination and 2-factored domination numbers of a graph*) study Domination and 2-factored domination numbers of a graph.

## Our Verified Contribution

1. **Universal 2-Factored Domination Gap proving classical domination `gDom <= g2Fac` satisfies `gDom + (g2Fac - gDom) = g2Fac`, attaining equality (`gDom = g2Fac`) iff 2-factor excess vanishes (`g2Fac - gDom = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Graph Domination vs 2-Factored Domination Excess Law) (Python `0/0/0`, `08b1ca0442a414ad`):** exact-Q/integer verification.
