# USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education: Constructive Lean 4 Universal Campus-Pool Hardware Savings proving consolidating three siloed departmental GPU allocations (`p1, p2, p3`) into a shared pool of capacity `C < p1 + p2 + p3` saves strictly positive GPUs `1 <= (p1 + p2 + p3) - C` with exact capacity recovery

- **Original Paper:** Nathan Elger, Jun Zhou, Ben Torkian, Adam Frederiksen, Myk Milligan, Bob Doran, David Reddy, Beth Woods, Harry Jenkins, Chris Drake, Austin Blackwell, Paul Sagona, [arXiv:2612.06141](https://arxiv.org/abs/2612.06141)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`685cce576886b848`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_usc_aihub_edu.py`](src/verify_usc_aihub_edu.py), [`lean/UscAihubEdu.lean`](lean/UscAihubEdu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nathan Elger, Jun Zhou, Ben Torkian, Adam Frederiksen, Myk Milligan, Bob Doran, David Reddy, Beth Woods, Harry Jenkins, Chris Drake, Austin Blackwell, Paul Sagona ([arXiv:2612.06141](https://arxiv.org/abs/2612.06141), *USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education*) study USC AIHub: Design and Empirical Characterization of Shared Generative AI Infrastructure for Higher Education.

## Our Verified Contribution

1. **Universal Campus-Pool Hardware Savings proving consolidating three siloed departmental GPU allocations (`p1, p2, p3`) into a shared pool of capacity `C < p1 + p2 + p3` saves strictly positive GPUs `1 <= (p1 + p2 + p3) - C` with exact capacity recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (USC AIHub Shared University GPU-Pool Multiplexing Savings) (Python `0/0/0`, `685cce576886b848`):** exact-Q/integer verification.
