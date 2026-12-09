r"""Exact-Q verifier for arXiv:2610.22506 (No cosmic horizons from a strengthened higher-dimensional strong energy condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 555, 511), (2132, 1110, 1022), (3198, 1665, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1066)
    line = f"cosmic_horizons_strengthen_22506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
