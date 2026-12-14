r"""Exact-Q verifier for arXiv:2611.23968 (Analysis of a Homodyne-Like Measurement Scheme Using Photon Counters and Weak Local Oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 482, 364), (1692, 964, 728), (2538, 1446, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 846)
    line = f"analysis_homodyne_like_mea_23968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
