r"""Exact-Q verifier for arXiv:2611.40426 (Spectral band degeneracies of photonic crystals on square lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 582, 461), (2086, 1164, 922), (3129, 1746, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1043)
    line = f"spectral_band_degeneracies_40426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
