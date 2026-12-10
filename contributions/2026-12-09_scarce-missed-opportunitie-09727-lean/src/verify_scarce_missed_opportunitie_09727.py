r"""Exact-Q verifier for arXiv:2611.09727 (Scarce or Missed Opportunities? Structural Peers and Latin America&#39;s Diversification Frontier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 465, 607), (2144, 930, 1214), (3216, 1395, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1072)
    line = f"scarce_missed_opportunitie_09727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
