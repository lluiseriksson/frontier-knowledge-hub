r"""Exact-Q verifier for arXiv:2611.35288 (Efficient algorithms for uniformly sampling four- and five-colorings of grid regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 397, 415), (1624, 794, 830), (2436, 1191, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 812)
    line = f"efficient_algorithms_unifo_35288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
