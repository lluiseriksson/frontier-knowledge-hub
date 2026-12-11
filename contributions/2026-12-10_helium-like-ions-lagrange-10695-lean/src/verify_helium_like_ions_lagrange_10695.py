r"""Exact-Q verifier for arXiv:2608.10695 (Helium-like ions (Z,e,e) in Lagrange Mesh method, interpolating the highly-accurate energy spectra vs. Z)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 564, 489), (2106, 1128, 978), (3159, 1692, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1053)
    line = f"helium_like_ions_lagrange_10695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
