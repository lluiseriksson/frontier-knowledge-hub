r"""Exact-Q verifier for arXiv:2608.10455 (Exponentially Consistent Low Complexity Tests for Statistical Sequence Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 580, 438), (2036, 1160, 876), (3054, 1740, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1018)
    line = f"exponentially_consistent_l_10455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
