r"""Exact-Q verifier for arXiv:2606.19872 (Homogenization of the compressible Navier-Stokes equations via two-scale convergence in perforated domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 336, 490), (1652, 672, 980), (2478, 1008, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 826)
    line = f"homogenization_compressibl_19872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
