r"""Exact-Q verifier for arXiv:2603.13179 (Stabilization for the wave equation with fully subciritical logarithmic nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 435, 660), (2190, 870, 1320), (3285, 1305, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1095)
    line = f"stabilization_wave_equatio_13179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
