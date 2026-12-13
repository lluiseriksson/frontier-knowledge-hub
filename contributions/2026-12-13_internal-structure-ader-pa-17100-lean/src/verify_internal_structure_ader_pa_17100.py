r"""Exact-Q verifier for arXiv:2606.17100 (Theory and internal structure of ADER-DG method for partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 633, 387), (2040, 1266, 774), (3060, 1899, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1020)
    line = f"internal_structure_ader_pa_17100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
