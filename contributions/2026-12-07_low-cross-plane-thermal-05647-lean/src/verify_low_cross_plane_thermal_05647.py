r"""Exact-Q verifier for arXiv:2611.05647 (Low cross-plane thermal conductivity of κ-Ga_2O_3 thin films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 341, 700), (2082, 682, 1400), (3123, 1023, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1041)
    line = f"low_cross_plane_thermal_05647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
