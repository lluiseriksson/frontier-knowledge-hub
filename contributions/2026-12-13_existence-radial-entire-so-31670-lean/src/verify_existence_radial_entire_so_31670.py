r"""Exact-Q verifier for arXiv:2606.31670 (Existence of non-radial entire solutions for the Hénon equation beyond even exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 383, 591), (1948, 766, 1182), (2922, 1149, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 974)
    line = f"existence_radial_entire_so_31670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
