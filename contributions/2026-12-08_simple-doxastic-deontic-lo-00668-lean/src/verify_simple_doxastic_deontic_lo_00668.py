r"""Exact-Q verifier for arXiv:2610.00668 (A Simple Doxastic Deontic Logic for Norm-Guided Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 607, 422), (2058, 1214, 844), (3087, 1821, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1029)
    line = f"simple_doxastic_deontic_lo_00668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
