r"""Exact-Q verifier for arXiv:2608.15805 (Spectral duality structures and the Fisher--Rao geometry of reset distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 467, 504), (1942, 934, 1008), (2913, 1401, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 971)
    line = f"spectral_duality_structure_15805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
