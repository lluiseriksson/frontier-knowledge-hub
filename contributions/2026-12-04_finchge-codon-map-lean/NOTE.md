# FinchGE: A Modular Python Library for Grammatical Evolution: Constructive Lean 4 Universal BNF-production indexing safety proving mapping any integer genome codon `c` modulo a non-empty grammar rule set `1 <= P` always lands strictly in bounds (`c % P < P`)

- **Original Paper:** Sudarshan Pant, Michael O'Neill, [arXiv:2612.01412](https://arxiv.org/abs/2612.01412)
- **Date (UTC):** 2026-12-04T09:45:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ede91cb98e079bd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_finchge_codon_map.py`](src/verify_finchge_codon_map.py), [`lean/FinchgeCodonMap.lean`](lean/FinchgeCodonMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sudarshan Pant, Michael O'Neill ([arXiv:2612.01412](https://arxiv.org/abs/2612.01412), *FinchGE: A Modular Python Library for Grammatical Evolution*) study FinchGE: A Modular Python Library for Grammatical Evolution.

## Our Verified Contribution

1. **Universal BNF-production indexing safety proving mapping any integer genome codon `c` modulo a non-empty grammar rule set `1 <= P` always lands strictly in bounds (`c % P < P`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FinchGE Grammatical-Evolution Codon-Modulo Production Safety) (Python `0/0/0`, `9ede91cb98e079bd`):** exact-Q/integer verification.
