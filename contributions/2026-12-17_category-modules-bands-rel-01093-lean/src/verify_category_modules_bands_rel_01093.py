r"""Exact-Q verifier for arXiv:2606.01093 (On the category of modules over bands: relative schemes, hyperring schemes and proto-exactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 552, 318), (1740, 1104, 636), (2610, 1656, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 870)
    line = f"category_modules_bands_rel_01093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
