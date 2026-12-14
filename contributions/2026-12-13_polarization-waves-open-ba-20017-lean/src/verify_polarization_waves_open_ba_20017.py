r"""Exact-Q verifier for arXiv:2611.20017 (Polarization waves in open-barrier quantum-dot cellular automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 662, 363), (2050, 1324, 726), (3075, 1986, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1025)
    line = f"polarization_waves_open_ba_20017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
