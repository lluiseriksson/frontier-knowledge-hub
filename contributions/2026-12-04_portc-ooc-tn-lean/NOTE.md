# portc: Parallel Out-of-Core Randomized Tensor-Network Compression: Constructive Lean 4 Universal Bond-Dimension Compression proving randomized SVD compression from input bond dimension `chiIn` to target `1 <= chiOut` (`chiOut < chiIn`) trims `chiIn - chiOut` singular values with `1 ≤ chiIn - chiOut`, `chiIn - chiOut < chiIn`, and `(chiIn - chiOut) + chiOut = chiIn`.

- **Original Paper:** Ramón L. Panadés-Barrueta, Davide Materia, Matteo A. C. Rossi et al., [arXiv:2611.37370](https://arxiv.org/abs/2611.37370)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9070378e1de16aa3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_portc_ooc_tn.py`](src/verify_portc_ooc_tn.py), [`lean/PortcOocTn.lean`](lean/PortcOocTn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ramón L. Panadés-Barrueta, Davide Materia, Matteo A. C. Rossi et al. ([arXiv:2611.37370](https://arxiv.org/abs/2611.37370), *portc: Parallel Out-of-Core Randomized Tensor-Network Compression*) study portc: Parallel Out-of-Core Randomized Tensor-Network Compression.

## Our Verified Contribution

1. **Universal Bond-Dimension Compression proving randomized SVD compression from input bond dimension `chiIn` to target `1 <= chiOut` (`chiOut < chiIn`) trims `chiIn - chiOut` singular values with `1 ≤ chiIn - chiOut`, `chiIn - chiOut < chiIn`, and `(chiIn - chiOut) + chiOut = chiIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (portc Out-of-Core Randomized Tensor-Network Bond-Dimension Truncation Identity) (Python `0/0/0`, `9070378e1de16aa3`):** exact-Q/integer verification.
