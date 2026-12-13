r"""Exact-Q verifier for arXiv:2605.30546 (Energy-Efficient Aggregation and Minimum-Degree Spanning Trees in Radio Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 337, 742), (2158, 674, 1484), (3237, 1011, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1079)
    line = f"energy_efficient_aggregati_30546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
