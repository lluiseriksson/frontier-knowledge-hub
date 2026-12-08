# Valley State Initialization Error Control in Silicon Spin Qubits

- **arXiv ID:** `2612.10990` (`quant-ph`)
- **Authors:** Chanung Park, Jaemin Park, Lucas E. A. Stehouwer, Davide Degli Esposti, Giordano Scappucci, Dohun Kim
- **Paper:** *Analysis and control of valley state initialization error in silicon spin qubits*
- **Corpus Coordinates:** Batch 251 (`#1961`), `SW=19968`, `CN=18472`

## Summary of Verified Results

1. **Exact 5-State Valley-Orbit Singlet Hamiltonian & Tunnel-Amplitude Conservation (`eq:t_intra_inter_model`, `eq:singlet_basis_model`):**
   Pure-`Fraction` algebra over rational Pythagorean half-angles $(\cos(\Delta\phi_v/2), \sin(\Delta\phi_v/2))$ proves $t_{\mathrm{intra}}^2 + t_{\mathrm{inter}}^2 = t_c^2$, exact symmetry and zero-trace off-diagonal invariants of the 5-dimensional singlet-ground-excited Hamiltonian $H_0(\varepsilon)$, and decoupled bright/dark state reduction when $t_{\mathrm{inter}} = 0$ ($\Delta\phi_v = 0$) or $t_{\mathrm{intra}} = 0$ ($\Delta\phi_v = \pi$).
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/SiliconSpinValleyInitError.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for valley splitting phase differentials, rational Pythagorean tunnel-coupling conservation, detuning trace balance, and dark-mode orthogonality.

## Verification

- Python (`python -W error verify_silicon_spin_valley_init_error.py`): zero-float exact rational matrix & Hamiltonian invariant verification.
- Lean 4.36.0 (`lean/SiliconSpinValleyInitError.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
