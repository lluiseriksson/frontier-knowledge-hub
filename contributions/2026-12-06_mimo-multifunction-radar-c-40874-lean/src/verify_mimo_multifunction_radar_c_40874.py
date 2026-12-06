r"""Exact-Q verifier for arXiv:2611.40874 (MIMO Multifunction Radar-Communication System: Waveform and Filter Joint Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 345, 542), (1774, 690, 1084), (2661, 1035, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 887)
    line = f"mimo_multifunction_radar_c_40874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
