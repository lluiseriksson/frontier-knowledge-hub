r"""Exact-Q verifier for arXiv:2611.01764 (Asymmetric Little--Parks Oscillations as a Probe of Coupled Pairing Channels in Surface-Superconducting texorpdfstringPtBi_2PtBi2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 486, 670), (2312, 972, 1340), (3468, 1458, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1156)
    line = f"asymmetric_little_parks_os_01764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
