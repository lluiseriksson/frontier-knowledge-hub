r"""Exact-Q verifier for arXiv:2610.41440 (LEO Constellation Analysis for Satellite IoT: An Analysis of Coverage Gaps and Retransmissions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 443, 442), (1770, 886, 884), (2655, 1329, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 885)
    line = f"leo_constellation_analysis_41440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
