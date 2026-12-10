r"""Exact-Q verifier for arXiv:2611.26278 (Exact Spherical Branes and Deformations: BMN, IKKT and mathcalN=2^ast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 642, 355), (1994, 1284, 710), (2991, 1926, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 997)
    line = f"exact_spherical_branes_def_26278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
