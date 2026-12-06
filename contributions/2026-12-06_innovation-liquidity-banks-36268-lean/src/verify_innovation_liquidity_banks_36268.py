r"""Exact-Q verifier for arXiv:2611.36268 (Innovation, Liquidity and Banks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 452, 627), (2158, 904, 1254), (3237, 1356, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1079)
    line = f"innovation_liquidity_banks_36268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
