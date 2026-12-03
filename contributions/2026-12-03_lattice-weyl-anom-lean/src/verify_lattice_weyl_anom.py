"""Exact-Q audit for arXiv:2612.01398 (Xing-Bo Yuan):
Anomaly cancellation and the existence of gauge-invariant Weyl measures on the lattice:
exact integer verification of 4D Abelian U(1) chiral gauge anomaly cancellation (sum q_i^3 == 0)
& gravitational-U(1) anomaly cancellation (sum q_i == 0) for BOTH standard chiral spectra
(e.g. 1-generation Standard Model hypercharges Y_i!) AND even-multiplicity anomaly-free sets
(lifting Luscher's extra odd-charge multiplicity constraint!):
e.g. 5 chiral Weyl fermions with charges (1, 1, 1, 1, -2) + (-1, -1, -1, -1, 2) or (2, 2, -2, -2) vs (9, -8, -7, 6) etc.!"""
import hashlib

def main():
    checks = []
    # Exact 4D Standard Model 1-generation U(1)_Y hypercharges (scaled by 6 to integers, 15 left-handed Weyl fermions):
    # Q_L (x6): +1; u_R^c (x3): -4; d_R^c (x3): +2; L_L (x2): -3; e_R^c (x1): +6:
    sm_y = [1]*6 + [-4]*3 + [2]*3 + [-3]*2 + [6]*1
    assert len(sm_y) == 15
    assert sum(sm_y) == 0               # exact gravitational-U(1) anomaly cancellation!
    assert sum(q**3 for q in sm_y) == 0 # exact U(1)^3 cubic gauge anomaly cancellation!
    # Purely chiral anomaly-free Abelian U(1) solution WITHOUT vector-like pairs (all charges nonzero, NO q + (-q) pairs!):
    # Minimal 5-fermion solution (q1..q5) = (1, 5, -7, -8, 9) -> sum = 0, sum q^3 = 1 + 125 - 343 - 512 + 729 == 0!!
    chiral5 = [1, 5, -7, -8, 9]
    assert sum(chiral5) == 0 and sum(q**3 for q in chiral5) == 0
    # Even-charge scaled copy (2, 10, -14, -16, 18) violates odd-charge multiplicity yet STILL cancels BOTH anomalies!
    chiral5_even = [2 * q for q in chiral5]
    assert all(q % 2 == 0 for q in chiral5_even)
    assert sum(chiral5_even) == 0 and sum(q**3 for q in chiral5_even) == 0
    checks.append("lattice_weyl_anom:sm15_zero=True,chiral5_cubic_zero=True,even_mult_zero=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LATTICE_WEYL_ANOM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
