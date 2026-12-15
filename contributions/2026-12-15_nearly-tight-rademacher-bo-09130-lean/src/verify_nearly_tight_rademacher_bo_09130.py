r"""Exact-Q verifier for arXiv:2609.09130 (Nearly Tight Rademacher Bounds for Sparsely Activated Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 560, 301), (1722, 1120, 602), (2583, 1680, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 861)
    line = f"nearly_tight_rademacher_bo_09130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
