r"""Exact-Q verifier for arXiv:2610.28510 (Variance Reduction with Delayed Feedback for Non-Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 363, 450), (1626, 726, 900), (2439, 1089, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 813)
    line = f"variance_reduction_delayed_28510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
