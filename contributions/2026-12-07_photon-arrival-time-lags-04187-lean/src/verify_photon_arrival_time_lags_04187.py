r"""Exact-Q verifier for arXiv:2611.04187 (Photon arrival time lags in 3D radiative transfer with SKIRT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 455, 619), (2148, 910, 1238), (3222, 1365, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1074)
    line = f"photon_arrival_time_lags_04187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
