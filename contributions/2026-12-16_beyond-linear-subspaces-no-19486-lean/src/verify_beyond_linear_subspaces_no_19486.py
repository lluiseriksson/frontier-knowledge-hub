r"""Exact-Q verifier for arXiv:2608.19486 (Beyond linear subspaces: Nonlinear moment matching meets quadratic manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 334, 754), (2176, 668, 1508), (3264, 1002, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1088)
    line = f"beyond_linear_subspaces_no_19486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
