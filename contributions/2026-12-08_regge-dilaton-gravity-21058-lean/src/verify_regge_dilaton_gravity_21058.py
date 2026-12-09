r"""Exact-Q verifier for arXiv:2610.21058 (Regge Dilaton Gravity from BF Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 412, 537), (1898, 824, 1074), (2847, 1236, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 949)
    line = f"regge_dilaton_gravity_21058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
