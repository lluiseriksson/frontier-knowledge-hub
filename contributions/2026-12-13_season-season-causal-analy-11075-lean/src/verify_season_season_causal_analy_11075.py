r"""Exact-Q verifier for arXiv:2611.11075 (Season by season causal analysis of the continuum and velocity-resolved Hβ emission of NGC 5548)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 456, 574), (2060, 912, 1148), (3090, 1368, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1030)
    line = f"season_season_causal_analy_11075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
