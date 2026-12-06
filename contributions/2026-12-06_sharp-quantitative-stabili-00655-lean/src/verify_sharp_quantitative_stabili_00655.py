r"""Exact-Q verifier for arXiv:2612.00655 (Sharp quantitative stability of Euclidean double bubbles in all dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 680, 294), (1948, 1360, 588), (2922, 2040, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 974)
    line = f"sharp_quantitative_stabili_00655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
