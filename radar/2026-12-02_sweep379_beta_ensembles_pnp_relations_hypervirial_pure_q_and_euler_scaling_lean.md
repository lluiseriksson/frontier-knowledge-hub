# Sweep #379 — Perturbative/Non-Perturbative Relations from Beta-Ensembles: Pure-Q Hypervirial Verification Through O(g^5) & Lean 4 Krefl-DU Scaling Equivalence (`arXiv:2612.02271`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Ilmar Gahramanov (Boğaziçi University / Khazar University) ([arXiv:2612.02271](https://arxiv.org/abs/2612.02271))
- **Contribution:** `contributions/2026-12-02_beta-ensembles-pnp-relations-hypervirial-pure-q-and-euler-scaling-lean` (#361)
- **Verification:** Python `0/0/0` (`a712ae7136154c52`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Independent Pure-`Q` Symbolic Hypervirial Verification Through `O(g^5)`:** computes `E_0..E_5` and `A_{4,1}..A_{4,4}` symbolically over `Q[B]` from first principles, matching every single fraction in Appendix F (including `B = 1/2` ground-state values `-30885/128, 916731/256`) and confirming Gahramanov's `O(g^4)` correction to `[GT]`!
  - **Constructive Lean 4 Equivalence of Krefl's Relation & Dunne–Ünsal's P/NP Relation:** proves the exact `iff` for both the cubic beta-ensemble (`hbar d_hbar A + (2/3) delta d_delta A = -B`) and Mathieu/Sine-Gordon (`hbar d_hbar A + Lambda d_Lambda A = -2B`), plus genus-two residue-preserving flow `V_tilde(a_2 - a_4^2/4) = 0`.
  - **Exact Krefl `(N,j) <-> (B,j)` Audit & Appendix G Leading-`j` Certificate:** confirms Gahramanov's `O(hbar)` correction to `[Krefl1]` and certifies `(-7/2, 41/4, -1151/24, 8871/32)` in the Lean kernel with zero axioms.
