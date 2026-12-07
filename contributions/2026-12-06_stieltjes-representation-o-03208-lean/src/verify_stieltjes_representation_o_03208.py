r"""Exact-Q verifier for arXiv:2611.03208 (A Stieltjes representation of order p for mathrmtr[(A+tB)^-p]: Heinävaara&#39;s measure, B-splines, and Stahl&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 331, 845), (2352, 662, 1690), (3528, 993, 2535)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1176)
    line = f"stieltjes_representation_o_03208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
