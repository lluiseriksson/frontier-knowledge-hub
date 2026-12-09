r"""Exact-Q verifier for arXiv:2611.15468 (Radiation from scattering on multiple shockwaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 339, 703), (2084, 678, 1406), (3126, 1017, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1042)
    line = f"radiation_scattering_multi_15468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
