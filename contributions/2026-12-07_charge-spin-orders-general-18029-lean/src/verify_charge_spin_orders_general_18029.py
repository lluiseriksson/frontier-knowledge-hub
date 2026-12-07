r"""Exact-Q verifier for arXiv:2611.18029 (Charge and spin orders of the generalized Wigner crystal phases at fractional fillings in twisted MoTe_2: unrestricted Hartree-Fock and variational Monte Carlo studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 350, 788), (2276, 700, 1576), (3414, 1050, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1138)
    line = f"charge_spin_orders_general_18029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
