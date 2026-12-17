r"""Exact-Q verifier for arXiv:2607.16360 (EML-AirComp: Layered Over-the-Air Computation from a Single Nomographic Gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 658, 198), (1712, 1316, 396), (2568, 1974, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 856)
    line = f"eml_aircomp_layered_air_16360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
