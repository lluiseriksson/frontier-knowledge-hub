# Sweep #5160 — Strict Convexity & Instability of Planar 4-Body Relative Equilibria (`arXiv:2612.05960`, Cycle #349)

- **Date:** 2026-12-04
- **Paper:** *Strict convexity of spectrally stable circular relative equilibria and regimes of elliptic instability in the planar four-body problem*, `arXiv:2612.05960` (`math.DS`)
- **Contribution:** [#5014 — `contributions/2026-12-04_four_body_relative_equilibria/NOTE.md`](../contributions/2026-12-04_four_body_relative_equilibria/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5185` | **Lemma ID:** `LEM-2026-12-04-333315709`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float 4x4 complex pencil + pocket identities + Schur complete square + Q(sqrt(3)) equilateral threshold verifier OVERALL: ALL PASS (SHA-256 `10aa584f8ed30a4fd1489f469e034618e3769a1d5f566bbc27524fb5ecc87856`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Canonical (H, S) Normal Form & Pockets (`Prop prop:normal-form`, `Cor cor:pockets`):** Built exact 4x4 complex block-pencil determinants over Q(i)[s], verifying P_ess(x), c2=(31+4g+g^2-F)/2, Newton bounds, F-window, and both pocket identities (`4c2-c3` and `c3`).
2. **Angular Schur Complement & Concave Coordinates (`Prop prop:schur`, `Sec 2.1`):** Proved the exact complete-square bound `(3r^2+t)*3*(1-r)^2 - t*(3*(1-r^2)-t) = (t - 3r(1-r))^2 >= 0` across 143 exact rational triples alongside `eq:harmonic-u` and `eq:g-identities`.
3. **Centered Equilateral Threshold (`Prop prop:eq-threshold`):** Verified Q(w,g)Q(-w,g) factorization in Q(sqrt(3)), `Q(1,2) < 0`, `Q(3/4,3)-Q_w^2/2 > 423/3584`, and isolated Meyer-Schmidt's double root `m_c(0) in (0.2744, 0.2745)` strictly within `(3/14, (81+64 sqrt(3))/249)`.
