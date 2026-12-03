"""Exact-Q audit for arXiv:2612.03802 (Yuya O. Nakagawa, Soichiro Nishio, Wataru Mizukami):
QSCI-seeded DMRG Rayleigh-Ritz variational energy bracket and strict initial
energy lowering from higher ground-state overlap."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two-level active-space Hamiltonian eigenvalues E0 = -5/2, E1 = 3/2 (gap = 4)
    e0, e1 = Fraction(-5, 2), Fraction(3, 2)
    # Random MPS initial state: ground weight w_rand = 1/4, excited weight = 3/4
    w_rand = Fraction(1, 4)
    e_rand = w_rand * e0 + (1 - w_rand) * e1  # -5/8 + 9/8 = 1/2
    # QSCI-seeded initial state: ground weight w_qsci = 9/10, excited weight = 1/10
    w_qsci = Fraction(9, 10)
    e_qsci = w_qsci * e0 + (1 - w_qsci) * e1  # -9/4 + 3/20 = -21/10
    assert e0 <= e_qsci < e_rand <= e1
    assert e_rand - e_qsci == (w_qsci - w_rand) * (e1 - e0) == Fraction(13, 5)
    checks.append(f"E_rand={e_rand},E_qsci={e_qsci},lowering={e_rand - e_qsci}")

    # Arbitrary unnormalized state (c0=3, c1=1): Rayleigh quotient bracket
    c0, c1 = Fraction(3), Fraction(1)
    rq = (e0 * c0**2 + e1 * c1**2) / (c0**2 + c1**2)
    assert e0 <= rq == Fraction(-21, 10) <= e1
    checks.append(f"rayleigh_quotient={rq}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QSCI_SEEDED_DMRG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
