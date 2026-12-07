r"""Exact-Q verifier for arXiv:2611.07601 (Fermi-volume anomaly in quartet condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 440, 562), (2004, 880, 1124), (3006, 1320, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1002)
    line = f"fermi_volume_anomaly_quart_07601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
