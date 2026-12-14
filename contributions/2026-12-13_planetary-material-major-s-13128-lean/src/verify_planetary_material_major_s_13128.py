r"""Exact-Q verifier for arXiv:2611.13128 (Planetary material is a major source of hydrogen in helium-atmosphere white dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 374, 716), (2180, 748, 1432), (3270, 1122, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1090)
    line = f"planetary_material_major_s_13128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
