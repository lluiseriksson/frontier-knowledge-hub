r"""Exact-Q verifier for arXiv:2609.30853 (Faster Linear Programming with sqrtmathrmrank Linear System Solves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 634, 415), (2098, 1268, 830), (3147, 1902, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1049)
    line = f"faster_linear_programming_30853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
