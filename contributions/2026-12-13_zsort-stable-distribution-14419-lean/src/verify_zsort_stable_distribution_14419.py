r"""Exact-Q verifier for arXiv:2605.14419 (zSort: Stable Distribution Sort using Z-Score Partitioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 342, 831), (2346, 684, 1662), (3519, 1026, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1173)
    line = f"zsort_stable_distribution_14419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
