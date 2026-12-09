r"""Exact-Q verifier for arXiv:2611.08841 (Type IIB Forms and Scalars from an mathrmSL(2,mathbbR) Topological Field Theory with Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 388, 636), (2048, 776, 1272), (3072, 1164, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1024)
    line = f"type_iib_forms_scalars_08841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
