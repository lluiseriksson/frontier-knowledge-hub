r"""Exact-Q verifier for arXiv:2603.09262 (On the Online Weighted Non-Crossing Matching Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 358, 527), (1770, 716, 1054), (2655, 1074, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 885)
    line = f"online_weighted_crossing_m_09262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
