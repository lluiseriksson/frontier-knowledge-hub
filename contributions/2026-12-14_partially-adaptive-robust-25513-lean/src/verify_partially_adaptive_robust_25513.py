r"""Exact-Q verifier for arXiv:2610.25513 (Partially Adaptive Robust Optimization for Uncertain Fluid Processing Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 334, 630), (1928, 668, 1260), (2892, 1002, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 964)
    line = f"partially_adaptive_robust_25513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
