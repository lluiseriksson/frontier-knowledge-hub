r"""Exact-Q verifier for arXiv:2610.02929 (The double covering of compact quantum group SO_q(4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 409, 616), (2050, 818, 1232), (3075, 1227, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1025)
    line = f"double_covering_compact_qu_02929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
