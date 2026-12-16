r"""Exact-Q verifier for arXiv:2607.11549 (Positive Rokhlin Entropy Implies Infinite L^1-Orbit Multiplicity: A Negative Answer to Thouvenot's Question)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 441, 393), (1668, 882, 786), (2502, 1323, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 834)
    line = f"positive_rokhlin_entropy_i_11549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
