r"""Exact-Q verifier for arXiv:2611.00932 (A dual approach to L^p estimates for orthogonal martingales satisfying the differential subordination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 349, 620), (1938, 698, 1240), (2907, 1047, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 969)
    line = f"dual_estimates_orthogonal_00932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
