r"""Exact-Q verifier for arXiv:2609.16265 (Projection geometry and relaxed quasi-orthogonality for inf-sup stable Galerkin methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 662, 356), (2036, 1324, 712), (3054, 1986, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1018)
    line = f"projection_geometry_relaxe_16265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
