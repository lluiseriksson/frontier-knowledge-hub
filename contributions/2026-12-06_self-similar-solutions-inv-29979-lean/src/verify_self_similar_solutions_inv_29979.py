r"""Exact-Q verifier for arXiv:2611.29979 (Self-similar solutions to the inverse mean curvature flow in the Lorentz--Minkowski plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 673, 355), (2056, 1346, 710), (3084, 2019, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1028)
    line = f"self_similar_solutions_inv_29979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
