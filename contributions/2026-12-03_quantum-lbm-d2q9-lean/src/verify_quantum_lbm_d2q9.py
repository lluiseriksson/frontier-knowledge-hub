"""Exact-Q audit for arXiv:2612.02030 (Madhava Syamlal, Carter Copen, Prakash Saini et al.):
A Variational Lattice Boltzmann Approach to Quantum Computational Fluid Dynamics:
exact rational verification of D2Q9 Lattice Boltzmann equilibrium weights & collision conservation:
D2Q9 weights [4/9, 1/9*4, 1/36*4] sum identically to 1, isotropic momentum sum_i w_i c_i == (0, 0),
and BGK relaxation f_i' = (1 - omega)*f_i + omega*f_i^{eq} strictly conserves mass sum f_i' == sum f_i!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact D2Q9 Lattice Boltzmann discrete velocity set & quadrature weights:
    # rest: (0,0) weight 4/9; 4 cardinal (+-1,0),(0,+-1) weight 1/9; 4 diagonal (+-1,+-1) weight 1/36:
    vels = [(0,0), (1,0), (-1,0), (0,1), (0,-1), (1,1), (-1,1), (1,-1), (-1,-1)]
    ws = [Fraction(4, 9)] + [Fraction(1, 9)]*4 + [Fraction(1, 36)]*4
    assert sum(ws) == 1
    assert sum(w * vx for w, (vx, _) in zip(ws, vels)) == 0
    assert sum(w * vy for w, (_, vy) in zip(ws, vels)) == 0
    # Second-order isotropy: sum w_i * vx^2 == sum w_i * vy^2 == c_s^2 == 1/3; cross sum w_i * vx * vy == 0!
    assert sum(w * vx * vx for w, (vx, _) in zip(ws, vels)) == Fraction(1, 3)
    assert sum(w * vy * vy for w, (_, vy) in zip(ws, vels)) == Fraction(1, 3)
    assert sum(w * vx * vy for w, (vx, vy) in zip(ws, vels)) == 0
    # Exact BGK collision mass conservation for any relaxation omega:
    rho = Fraction(5, 2)
    f = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4), Fraction(1, 2), Fraction(0),
         Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    assert sum(f) == rho
    feq = [rho * w for w in ws]
    for omega in (Fraction(1, 2), Fraction(1), Fraction(3, 2)):
        f_post = [(1 - omega) * fi + omega * eq for fi, eq in zip(f, feq)]
        assert sum(f_post) == rho
    checks.append("quantum_lbm_d2q9:weights_iso_cs2_1_3=True,bgk_mass_cons=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QUANTUM_LBM_D2Q9:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
