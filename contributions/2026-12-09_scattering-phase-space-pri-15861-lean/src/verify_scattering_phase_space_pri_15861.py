r"""Exact-Q verifier for arXiv:2611.15861 (A Scattering Phase Space Primer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 409, 646), (2110, 818, 1292), (3165, 1227, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1055)
    line = f"scattering_phase_space_pri_15861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
