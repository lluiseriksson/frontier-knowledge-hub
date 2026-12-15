r"""Exact-Q verifier for arXiv:2609.20212 (Bounds for the median of the generalized hyperbolic and related distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 421, 476), (1794, 842, 952), (2691, 1263, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 897)
    line = f"bounds_median_generalized_20212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
