"""Exact-Q audit for arXiv:2612.04203 (Bin Huang):
Fracton-dipole matter: exact charge & dipole conservation under symmetric
quadrupole moves, Machian weighted graph-Laplacian zero mode (vanishing common
dc conductivity), and 1/h relative pair mobility."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. 3-site dipole-conserving quadrupole move at site j=5:
    # (n4, n5, n6) = (2, 7, 3) -> move d = 2 -> (4, 3, 5)
    j = 5
    n = [2, 7, 3]
    d = 2
    n2 = [n[0] + d, n[1] - 2 * d, n[2] + d]
    Q1, Q2 = sum(n), sum(n2)
    P1 = (j - 1) * n[0] + j * n[1] + (j + 1) * n[2]
    P2 = (j - 1) * n2[0] + j * n2[1] + (j + 1) * n2[2]
    assert Q1 == Q2 == 12
    assert P1 == P2 == 61
    # Single-particle hop (2,7,3) -> (2,6,4) conserves Q but breaks dipole by +1
    n_hop = [2, 6, 4]
    P_hop = (j - 1) * n_hop[0] + j * n_hop[1] + (j + 1) * n_hop[2]
    assert sum(n_hop) == Q1 and P_hop - P1 == 1
    checks.append(f"Q={Q1},P={P1},hop_dP={P_hop - P1}")

    # 2. Machian inverse-distance relative mobility w(h) = 1/h and Laplacian energy w*(u1-u2)^2
    h1, h2 = Fraction(2), Fraction(6)
    w1, w2 = Fraction(1) / h1, Fraction(1) / h2
    assert w1 == Fraction(1, 2) > Fraction(1, 6) == w2
    # Common mode u1 = u2 = 5 -> zero dissipation; counterflow u1 = 3, u2 = -3 -> positive
    e_comm = w1 * (Fraction(5) - Fraction(5)) ** 2
    e_cnt = w1 * (Fraction(3) - Fraction(-3)) ** 2
    assert e_comm == 0 and e_cnt == 18 > 0
    checks.append(f"machian:w_ratio={w1/w2},E_comm={e_comm},E_cnt={e_cnt}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FRACTON_DIPOLE_MACHIAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
