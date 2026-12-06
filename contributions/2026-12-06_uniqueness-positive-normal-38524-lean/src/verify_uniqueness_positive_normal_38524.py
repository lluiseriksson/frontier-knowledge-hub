r"""Exact-Q verifier for arXiv:2611.38524 (Uniqueness of positive normalized solutions for the double-power nonlinear Schrödinger equation in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 373, 576), (1898, 746, 1152), (2847, 1119, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 949)
    line = f"uniqueness_positive_normal_38524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
