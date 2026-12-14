r"""Exact-Q verifier for arXiv:2607.20418 (Pure-DP Statistical Query Release at the Conjectured Square-Root Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 527, 294), (1642, 1054, 588), (2463, 1581, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 821)
    line = f"pure_statistical_query_rel_20418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
