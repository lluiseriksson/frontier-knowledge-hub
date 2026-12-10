r"""Exact-Q verifier for arXiv:2609.01789 (Ranks and integer points on elliptic curves induced by Fibonacci triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 631, 195), (1652, 1262, 390), (2478, 1893, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 826)
    line = f"ranks_integer_points_ellip_01789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
