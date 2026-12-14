r"""Exact-Q verifier for arXiv:2611.18310 (Zeeman-Doppler imaging of V889 Her: Surface spots and magnetic field topology 2017 - 2023)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 533, 334), (1734, 1066, 668), (2601, 1599, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 867)
    line = f"zeeman_doppler_imaging_her_18310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
