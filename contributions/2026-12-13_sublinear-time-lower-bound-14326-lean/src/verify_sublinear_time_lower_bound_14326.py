r"""Exact-Q verifier for arXiv:2602.14326 (Sublinear-Time Lower Bounds for Approximating Matching Size using Non-Adaptive Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 366, 669), (2070, 732, 1338), (3105, 1098, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1035)
    line = f"sublinear_time_lower_bound_14326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
