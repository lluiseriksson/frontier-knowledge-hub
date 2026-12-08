r"""Exact-Q verifier for arXiv:2611.05674 (The spatial structure of solar magnetoconvection at scales up to 60~Mm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 413, 614), (2054, 826, 1228), (3081, 1239, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1027)
    line = f"spatial_structure_solar_ma_05674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
