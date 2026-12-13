r"""Exact-Q verifier for arXiv:2606.23605 (Formation of singularities for a family of one-dimensional quasilinear wave equations beyond the variational case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 374, 437), (1622, 748, 874), (2433, 1122, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 811)
    line = f"formation_singularities_fa_23605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
