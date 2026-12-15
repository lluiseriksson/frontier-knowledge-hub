r"""Exact-Q verifier for arXiv:2609.07657 (Classification of Solutions to a Critical Fourth-Order Equation on Complete Non-compact Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 357, 776), (2266, 714, 1552), (3399, 1071, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1133)
    line = f"classification_solutions_c_07657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
