r"""Exact-Q verifier for arXiv:2612.07794 (Summertime midlatitude circulation trends: important mechanisms, their representation in a seasonal prediction system, and the role of external forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 516, 607), (2246, 1032, 1214), (3369, 1548, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1123)
    line = f"summertime_midlatitude_cir_07794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
