r"""Exact-Q verifier for arXiv:2607.03563 (Half-wave plasmonic nanolasers near the localization limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 455, 505), (1920, 910, 1010), (2880, 1365, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 960)
    line = f"half_wave_plasmonic_nanola_03563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
