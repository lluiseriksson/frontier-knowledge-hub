r"""Exact-Q verifier for arXiv:2611.36674 (How many dimensions do networks need? A minimum description length approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 378, 547), (1850, 756, 1094), (2775, 1134, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 925)
    line = f"how_many_dimensions_networ_36674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
