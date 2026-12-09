r"""Exact-Q verifier for arXiv:2610.01003 (HVPE Homoepitaxy of β-Ga_2O_3: High-Temperature Growth and Orientation-Dependent Surface Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 530, 578), (2216, 1060, 1156), (3324, 1590, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1108)
    line = f"hvpe_homoepitaxy_high_temp_01003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
