# Sweep #453 — DG-Resolutions via Discrete Morse Theory: Complete Lean 4 Proofs of Taylor Sign & Multidegree Cocycles (n:sign, p:TaylorIsDGR) + Full DG-Algebra & Complete Morse-Matching Audit (`arXiv:2612.00634`)

- **Date (UTC):** 2026-12-02T21:49:27Z
- **Original author(s):** Reid Buchanan, Trung Chau & Jeffrey Mermin ([arXiv:2612.00634](https://arxiv.org/abs/2612.00634))
- **Contribution:** `contributions/2026-12-02_dg-resolutions-discrete-morse-taylor-sign-mdeg-cocycles-and-matching-lean` (#436)
- **Verification:** Python `0/0/0` (`060617ddc980caad`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`):** proves **Notation `n:sign`**'s graded anticommutativity (`invCount(sig, tau) + invCount(tau, sig) = |sig|*|tau|`) and exact associativity cocycle for arbitrary disjoint finite lists, the `lcm` multidegree-ratio associativity cocycle of **Proposition `p:TaylorIsDGR`**, and a kernel cert for complete Morse matchings on `C_3`, `P_4`, and `P_5`.
  - **Full Taylor DG-Algebra & Kahn-Acyclic Morse Audit:** exhaustively checks `partial^2 = 0`, graded anticommutativity, associativity, and the graded Leibniz rule across `6` edge ideals (including Avramov's `P_6` with `32` basis elements and `1,024` Leibniz pairs), and verifies disjointness, homogeneity, acyclicity, and minimal Betti numbers on `C_3` (`[1,3,2]`), `P_4` (`[1,3,2]`), and `P_5` (`[1,4,4,1]`) (`0/0/0`).
