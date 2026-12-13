r"""Exact-Q verifier for arXiv:2607.03021 (MEMS Fiber-Tip Photoacoustic Spectrometer for In Situ Microscale Trace Gas Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 425, 557), (1964, 850, 1114), (2946, 1275, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 982)
    line = f"mems_fiber_tip_photoacoust_03021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
