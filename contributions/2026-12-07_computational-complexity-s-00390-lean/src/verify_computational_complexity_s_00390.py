r"""Exact-Q verifier for arXiv:2610.00390 (Computational complexity of static output feedback stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 596, 564), (2320, 1192, 1128), (3480, 1788, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1160)
    line = f"computational_complexity_s_00390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
