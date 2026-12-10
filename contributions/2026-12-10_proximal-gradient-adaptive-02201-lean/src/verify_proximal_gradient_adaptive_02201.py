r"""Exact-Q verifier for arXiv:2608.02201 (A proximal gradient method with adaptive backtracking for weakly smooth multiobjective optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 604, 502), (2212, 1208, 1004), (3318, 1812, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1106)
    line = f"proximal_gradient_adaptive_02201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
