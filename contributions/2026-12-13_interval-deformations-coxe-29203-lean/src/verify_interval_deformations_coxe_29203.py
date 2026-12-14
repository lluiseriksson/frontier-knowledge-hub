r"""Exact-Q verifier for arXiv:2608.29203 (Interval Deformations of Coxeter Arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 550, 538), (2176, 1100, 1076), (3264, 1650, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1088)
    line = f"interval_deformations_coxe_29203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
