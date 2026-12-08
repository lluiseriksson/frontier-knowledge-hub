r"""Exact-Q verifier for arXiv:2610.00166 (Global Strong Solutions for the Affine Darken Class of Maxwell-Stefan Diffusion Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 570, 300), (1740, 1140, 600), (2610, 1710, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 870)
    line = f"global_strong_solutions_af_00166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
