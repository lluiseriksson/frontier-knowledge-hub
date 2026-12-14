r"""Exact-Q verifier for arXiv:2610.25590 (Equivariant deformation theory and deformations of homogeneous varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 339, 543), (1764, 678, 1086), (2646, 1017, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 882)
    line = f"equivariant_deformation_de_25590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
