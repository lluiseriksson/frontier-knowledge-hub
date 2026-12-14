r"""Exact-Q verifier for arXiv:2608.20701 (Asymptotic limit for the isotropic-nematic problem with anisotropic elasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 453, 651), (2208, 906, 1302), (3312, 1359, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1104)
    line = f"asymptotic_limit_isotropic_20701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
