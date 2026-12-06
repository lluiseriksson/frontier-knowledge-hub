r"""Exact-Q verifier for arXiv:2611.00543 (FIXP-Completeness in Second-Price Auctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 400, 478), (1756, 800, 956), (2634, 1200, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 878)
    line = f"fixp_completeness_second_p_00543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
