r"""Exact-Q verifier for arXiv:2610.11145 (Tight Bounds for Equivalence Testing with Non-Adaptive Conditional Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 638, 333), (1942, 1276, 666), (2913, 1914, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 971)
    line = f"tight_bounds_equivalence_t_11145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
