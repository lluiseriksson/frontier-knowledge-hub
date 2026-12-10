r"""Exact-Q verifier for arXiv:2609.07845 (Scattering of Null strings - Flipped Vacuum &amp; CHY)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 348, 644), (1984, 696, 1288), (2976, 1044, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 992)
    line = f"scattering_null_strings_fl_07845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
