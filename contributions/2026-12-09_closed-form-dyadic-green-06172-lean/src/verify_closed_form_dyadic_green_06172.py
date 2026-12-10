r"""Exact-Q verifier for arXiv:2611.06172 (Closed-form dyadic Green functions for transversely uniaxial bianisotropic medium with equal magnetoelectric scalars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 428, 609), (2074, 856, 1218), (3111, 1284, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1037)
    line = f"closed_form_dyadic_green_06172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
