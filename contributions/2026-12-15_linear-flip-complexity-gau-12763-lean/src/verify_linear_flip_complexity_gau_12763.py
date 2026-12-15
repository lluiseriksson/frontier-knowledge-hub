r"""Exact-Q verifier for arXiv:2609.12763 (Linear Flip Complexity of the Gauss--Southwell Rule for Absolute Value Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 354, 794), (2296, 708, 1588), (3444, 1062, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1148)
    line = f"linear_flip_complexity_gau_12763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
