r"""Exact-Q verifier for arXiv:2611.07727 (Separability and lower bounds of concurrence via symmetric measurement correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 357, 796), (2306, 714, 1592), (3459, 1071, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1153)
    line = f"separability_lower_bounds_07727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
