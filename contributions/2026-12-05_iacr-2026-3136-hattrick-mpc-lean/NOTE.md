# HatTrick: Dishonest-Majority MPC with Half-Authenticated Triples (iacr:2026/3136, Hasler): Constructive Lean 4.36.0 Bandwidth Split

- **Original Source:** Sebastian Hasler, [iacr:2026/3136](https://eprint.iacr.org/2026/3136)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a2c06882a8222dc4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hattrick_half_auth_mpc.py`](src/verify_hattrick_half_auth_mpc.py), [`lean/HattrickHalfAuthMpc.lean`](lean/HattrickHalfAuthMpc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Sebastian Hasler ([iacr:2026/3136](https://eprint.iacr.org/2026/3136), *HatTrick: Efficient Dishonest-Majority MPC with Half-Authenticated Triples*) cuts dishonest-majority MPC offline MAC communication nearly in half.

## Our Verified Contribution

1. **Universal Half-Authenticated Preprocessing Bandwidth Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q SPDZ-vs-HatTrick Triple Overhead Audit (Python `0/0/0`, `a2c06882a8222dc4`):** exact-Q/integer verification.
