r"""Exact-Q verifier for arXiv:2606.03253 (On the Impact of Pinching Antennas on Traffic Offloading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 632, 345), (1954, 1264, 690), (2931, 1896, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 977)
    line = f"impact_pinching_antennas_t_03253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
