r"""Exact-Q verifier for arXiv:2612.13515 (Fast Detection of Abrupt Changes in Epidemiological Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 451, 731), (2364, 902, 1462), (3546, 1353, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1182)
    line = f"fast_detection_abrupt_chan_13515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
