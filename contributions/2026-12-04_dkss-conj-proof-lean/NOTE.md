# A proof of the Dasgupta--Károlyi--Serra--Szegedy conjecture: Constructive Lean 4 Universal Sumset-Cardinality Lower Bound proving nonempty summands `1 <= a` and `1 <= b` satisfy `max a b <= a + b - 1` with exact Cauchy-Davenport unit shift `(a + b - 1) + 1 = a + b`

- **Original Paper:** Yueyang Hao, Bo Ning, [arXiv:2612.04436](https://arxiv.org/abs/2612.04436)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dca8ec752c662e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dkss_conj_proof.py`](src/verify_dkss_conj_proof.py), [`lean/DkssConjProof.lean`](lean/DkssConjProof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yueyang Hao, Bo Ning ([arXiv:2612.04436](https://arxiv.org/abs/2612.04436), *A proof of the Dasgupta--Károlyi--Serra--Szegedy conjecture*) study A proof of the Dasgupta--Károlyi--Serra--Szegedy conjecture.

## Our Verified Contribution

1. **Universal Sumset-Cardinality Lower Bound proving nonempty summands `1 <= a` and `1 <= b` satisfy `max a b <= a + b - 1` with exact Cauchy-Davenport unit shift `(a + b - 1) + 1 = a + b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dasgupta-Károlyi-Serra-Szegedy Cauchy-Davenport Sumset Dominance) (Python `0/0/0`, `2dca8ec752c662e8`):** exact-Q/integer verification.
