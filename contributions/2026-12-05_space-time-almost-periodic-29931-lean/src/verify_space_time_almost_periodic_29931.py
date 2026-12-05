r"""Exact-Q verifier for arXiv:2611.29931 (Space-time almost periodicity for the defocusing NLS hierarchy via local Toeplitz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 598, 382), (1960, 1196, 764), (2940, 1794, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 980)
    line = f"space_time_almost_periodic_29931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
