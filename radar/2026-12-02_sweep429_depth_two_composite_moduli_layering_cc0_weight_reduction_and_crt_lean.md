# Sweep #429 — Depth-Two Lower Bounds for Inner Product & Kronecker Powers (Composite Moduli): Lean 4 Proofs of Circuit Layering (lin:lem-layer), CC^0 Weight Reduction (M:cor-cc0) & CRT Cert (`arXiv:2612.00720`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Tejasvi Singh Tomar ([arXiv:2612.00720](https://arxiv.org/abs/2612.00720))
- **Contribution:** `contributions/2026-12-02_depth-two-composite-moduli-layering-cc0-weight-reduction-and-crt-lean` (#412)
- **Verification:** Python `0/0/0` (`f12faf57ba84a9ab`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the depth-`d` layering wire bound `<= d*s` and depth-2 decomposition bound `size(D) + nnz(Z) <= 2*size(D)` (`lin:lem-layer`), modular weight reduction `MOD_{m'} -> SYM_{m'-1}` (`M:cor-cc0`), rectangle price bound algebra (`lin:bb-rect`), and a ZERO-AXIOM CRT bijection certificate for `Z_6` and `Z_{30}` with `D(6)=2, D(12)=3, D(30)=4`.
  - **Executable Layering & Modular Audit:** implements exact `lin:lem-layer` transformation on concrete depth-2/3/4 linear circuits over `Z` (verifying exact matrix equality & wire bounds), plus `1,024` `CC^0` modular weight-reduction checks and `8` composite moduli up to `m = 60`.
