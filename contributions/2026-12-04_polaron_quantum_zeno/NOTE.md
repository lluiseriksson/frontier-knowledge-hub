# Cycle #413: arXiv:2612.06317 — Polaron Quantum Zeno Effect & Monitored Hubbard–Holstein Dynamics

- **Paper:** *Polaron quantum Zeno effect and many-body entanglement dynamics on a monitored Hubbard--Holstein quantum simulator* ([arXiv:2612.06317](https://arxiv.org/abs/2612.06317), Chan Bin Bark et al.)
- **Category:** `quant-ph` / `cond-mat.str-el`
- **Target Score:** `7,220 / 7,220` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Truncated 2-Qubit Phonon Displacement Operator Algebra (`Eq. eq:Vmain`):**
   - For the binary encoding $n = q_0 + 2q_1 \le 3$, $\hat x = b + b^\dagger$ splits by parity into two $2\times 2$ blocks ($\hat x^2_{\text{even}}, \hat x^2_{\text{odd}}$), both with exact trace $6$ and determinant $3$, giving minimal polynomial $\lambda^4 - 6\lambda^2 + 3 = H_4(\lambda/\sqrt{2})/4 = 0$.
   - Verified over pure rationals that the two-qubit Pauli isomorphism $V \hat x V^\dagger = a Z_0 + b Z_1$ has exact invariants $a^2 + b^2 = 3$, $(2ab)^2 = 6$, and reproduces all Newton trace moments $\operatorname{Tr}(\hat x^{2k}) = [4, 12, 60, 324, 1764]$ ($k = 0\dots 4$) with zero extra two-qubit gates.
2. **Electron–Phonon Einselection Density Matrix & Rényi Saturation (`Eq. eq:rho`):**
   - Verified exact reduced density matrix purity $\operatorname{Tr}(\rho_{\rm e}^2) = (1 + 3 r^2)/4$ for 4 distinguishable displaced sites ($[1, 7/16, 19/64, 1/4]$ as local phonon overlap $r \to 0$, saturating $S_2 \to \log_2 4 = 2$ bits) and diagonal purity $11/64$ on a 7-site symmetric packet.
3. **Staggered CDW vs Spin Structure Factors (`Eq. eq:sf`) & Lang–Firsov Crossover:**
   - Verified initial structure factors on an $L = 6$ chain: CDW state $|(2,0,2,0,2,0)\rangle$ gives $S_{\rm CDW} = 6, S_{\rm spin} = 0$, while the 3-singlet dimer state gives $S_{\rm CDW} = 0, S_{\rm spin} = 1/2$.
   - Verified Lang–Firsov crossover brackets $U_{\rm eff} = U - 2g^2/\omega_0 = 0$ at $\omega_0 = 1$: $g_c^2 \in \{1, 2, 3\}$ for $U \in \{2, 4, 6\}$ (`u_eff` sign flips at $[7/5, 3/2]$ for $U=4$ and $[17/10, 9/5]$ for $U=6$).

## 2. Verification Artifacts
- [verify_polaron_quantum_zeno.py](verify_polaron_quantum_zeno.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = cbd38f4111a3c84be5270809ddcf95fb0889fcd488a3aa18dfe8e49d750713f9`).
- [PolaronQuantumZeno.lean](PolaronQuantumZeno.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_polaron_quantum_zeno.json](cert_polaron_quantum_zeno.json): canonical JSON certificate.
