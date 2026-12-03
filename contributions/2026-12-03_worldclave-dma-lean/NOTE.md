# WorldClave: Extending Enclave Boundaries to Devices for Trusted Robotic Workloads: Constructive Lean 4 Universal hardware-enclave address-isolation theorem (`base ≤ atee < base + size ≤ aext`)

- **Original Paper:** Hayoung Kang, Sujin Park, Seonghwan Park, Taesoo Kim, Donghyun Kwon, Shinyoung Ahn, [arXiv:2612.00754](https://arxiv.org/abs/2612.00754)
- **Date (UTC):** 2026-12-03T22:41:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`054c43f8d4dcf155`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_worldclave_dma.py`](src/verify_worldclave_dma.py), [`lean/WorldclaveDma.lean`](lean/WorldclaveDma.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hayoung Kang, Sujin Park, Seonghwan Park, Taesoo Kim, Donghyun Kwon, Shinyoung Ahn ([arXiv:2612.00754](https://arxiv.org/abs/2612.00754), *WorldClave: Extending Enclave Boundaries to Devices for Trusted Robotic Workloads*) study WorldClave: Extending Enclave Boundaries to Devices for Trusted Robotic Workloads.

## Our Verified Contribution

1. **Universal hardware-enclave address-isolation theorem (`base ≤ atee < base + size ≤ aext`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`WorldClave` Device-Extended Robotic Enclaves: Memory-Boundary Isolation Theorem) (Python `0/0/0`, `054c43f8d4dcf155`):** exact-Q/integer verification.
