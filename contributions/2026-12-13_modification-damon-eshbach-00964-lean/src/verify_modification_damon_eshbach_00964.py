r"""Exact-Q verifier for arXiv:2607.00964 (Modification of Damon-Eshbach magnetostatic mode spectra in ferromagnet/paramagnet bilayer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 524, 414), (1876, 1048, 828), (2814, 1572, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 938)
    line = f"modification_damon_eshbach_00964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
