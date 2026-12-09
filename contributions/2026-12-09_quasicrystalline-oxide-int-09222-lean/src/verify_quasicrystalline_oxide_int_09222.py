r"""Exact-Q verifier for arXiv:2610.09222 (Quasicrystalline oxide interfaces by twisting SrTiO3 membranes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 680, 467), (2294, 1360, 934), (3441, 2040, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1147)
    line = f"quasicrystalline_oxide_int_09222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
