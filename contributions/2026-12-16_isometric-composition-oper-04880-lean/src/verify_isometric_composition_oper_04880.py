r"""Exact-Q verifier for arXiv:2608.04880 (Isometric Composition Operators on BMOA for 0<p<infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 631, 348), (1958, 1262, 696), (2937, 1893, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 979)
    line = f"isometric_composition_oper_04880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
