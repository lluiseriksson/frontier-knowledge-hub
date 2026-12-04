# Hybrid Physical-Layer and ML-KEM-768 Key Establishment for 5G NR: Composing Entropy-Bounded Channel Keys with a Post-Quantum KEM over RRC: Constructive Lean 4 Universal hybrid-key security-margin bound proving composing ML-KEM-768 entropy `hKEM` with independent positive physical-layer channel entropy `1 <= hPhy` strictly increases combined key entropy (`hKEM < hKEM + hPhy`)

- **Original Paper:** Sachinkumar B. Mallikarjun, Hans D. Schotten, [arXiv:2612.00403](https://arxiv.org/abs/2612.00403)
- **Date (UTC):** 2026-12-04T07:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dea6aba18700e7da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlkem768_5gnr_key.py`](src/verify_mlkem768_5gnr_key.py), [`lean/Mlkem7685gnrKey.lean`](lean/Mlkem7685gnrKey.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sachinkumar B. Mallikarjun, Hans D. Schotten ([arXiv:2612.00403](https://arxiv.org/abs/2612.00403), *Hybrid Physical-Layer and ML-KEM-768 Key Establishment for 5G NR: Composing Entropy-Bounded Channel Keys with a Post-Quantum KEM over RRC*) study Hybrid Physical-Layer and ML-KEM-768 Key Establishment for 5G NR: Composing Entropy-Bounded Channel Keys with a Post-Quantum KEM over RRC.

## Our Verified Contribution

1. **Universal hybrid-key security-margin bound proving composing ML-KEM-768 entropy `hKEM` with independent positive physical-layer channel entropy `1 <= hPhy` strictly increases combined key entropy (`hKEM < hKEM + hPhy`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (5G NR Hybrid ML-KEM-768 + Physical-Layer Entropy-Composition Bound) (Python `0/0/0`, `dea6aba18700e7da`):** exact-Q/integer verification.
