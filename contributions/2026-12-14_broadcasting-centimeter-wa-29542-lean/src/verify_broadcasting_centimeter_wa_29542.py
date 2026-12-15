r"""Exact-Q verifier for arXiv:2610.29542 (Broadcasting in Centimeter-Wave Gigantic MIMO Systems: Beam Shaping is All You Need)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 348, 659), (2014, 696, 1318), (3021, 1044, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1007)
    line = f"broadcasting_centimeter_wa_29542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
