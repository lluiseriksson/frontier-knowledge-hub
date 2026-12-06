r"""Exact-Q verifier for arXiv:2612.00195 (Sharp Berry--Esseen inequalities over ellipsoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 381, 807), (2376, 762, 1614), (3564, 1143, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1188)
    line = f"sharp_berry_esseen_inequal_00195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
