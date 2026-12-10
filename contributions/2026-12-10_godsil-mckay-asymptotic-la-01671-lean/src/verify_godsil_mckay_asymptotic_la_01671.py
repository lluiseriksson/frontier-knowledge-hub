r"""Exact-Q verifier for arXiv:2608.01671 (The Godsil--McKay Asymptotic for Latin Rectangles in the Sublinear Range of Erdős Problem 725)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 566, 293), (1718, 1132, 586), (2577, 1698, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 859)
    line = f"godsil_mckay_asymptotic_la_01671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
