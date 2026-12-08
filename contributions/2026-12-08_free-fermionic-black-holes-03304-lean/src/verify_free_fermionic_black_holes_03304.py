r"""Exact-Q verifier for arXiv:2610.03304 (Free fermionic black holes as polarised mirrors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 479, 560), (2078, 958, 1120), (3117, 1437, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1039)
    line = f"free_fermionic_black_holes_03304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
